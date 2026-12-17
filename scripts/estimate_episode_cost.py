#!/usr/bin/env python3
"""Zero-dependency December 2026 AI Video & Short Drama Cost Estimator.

Matches live Story AI by StoryQZ billing rules (https://storyqz.com/tools/kling-pixverse-muse-cost-calculator):
  - muse-video-2:     720p, 4-30s, 3 credits/sec (1-10 ref images free)
  - pixverse-v7-low:  480p/720p/1080p/2k, 3-60s, output seconds ONLY (ref videos FREE!)
  - pixverse-v7-std:  480p/720p/1080p/2k, 3-60s, output + ref video seconds (max 90s)
  - kling-4.5-28off:  480p/1080p, 4-45s, Full-power 28% Off (First+Last Frame free)
  - kling-4.5-std:    480p/1080p, 3-45s, Standard channel
  - happywan-low:     480p/720p/1080p, 2-45s, output + ref video seconds
"""
from __future__ import annotations

import argparse
import math
from decimal import Decimal, ROUND_CEILING

USD_PER_CREDIT_PACK = Decimal("0.005")  # $5 = 1,000 credits


def ceil_dec(value: Decimal) -> int:
    return int(value.to_integral_value(rounding=ROUND_CEILING))


def estimate_clip(model: str, duration: int, resolution: str, ref_video: int = 0) -> tuple[int, str]:
    res = resolution.lower()
    if model == "muse-video-2":
        d = max(4, min(30, duration))
        return d * 3, f"720p · {d}s (3 cr/s flat; ref video N/A)"
    if model == "pixverse-v7-low":
        d = max(3, min(60, duration))
        rates = {"480p": Decimal("7.2"), "720p": Decimal("14.2"), "1080p": Decimal("28.4"), "2k": Decimal("53.4")}
        r = res if res in rates else "720p"
        return ceil_dec(Decimal(d) * rates[r]), f"{r.upper()} · {d}s output only ({ref_video}s ref video = 0 extra cr!)"
    if model == "pixverse-v7-std":
        d = max(3, min(60, duration))
        rates = {"480p": Decimal("9"), "720p": Decimal("17.75"), "1080p": Decimal("35.5"), "2k": Decimal("66.75")}
        r = res if res in rates else "720p"
        billed = min(90, d + max(0, ref_video))
        return ceil_dec(Decimal(billed) * rates[r]), f"{r.upper()} · {billed}s billed ({d}s out + {ref_video}s ref)"
    if model == "kling-4.5-28off":
        d = max(4, min(45, duration))
        r = "480p" if res == "480p" else "1080p"
        cny_rate = Decimal("0.33") if r == "480p" else Decimal("1.2375")
        return ceil_dec(Decimal(d) * cny_rate / Decimal("0.035")), f"{r.upper()} · {d}s (Full-power 28% Off)"
    if model == "kling-4.5-std":
        d = max(3, min(45, duration))
        r = "480p" if res == "480p" else "1080p"
        rate = Decimal("11") if r == "480p" else Decimal("44.25")
        return ceil_dec(Decimal(d) * rate), f"{r.upper()} · {d}s (Standard)"
    if model == "happywan-low":
        d = max(2, min(45, duration))
        rates = {"480p": Decimal("0.4286"), "720p": Decimal("0.8571"), "1080p": Decimal("1.7143")}
        r = res if res in rates else "720p"
        billed = d + max(0, ref_video)
        return ceil_dec(Decimal(billed) * rates[r] * Decimal("25")), f"{r.upper()} · {billed}s billed ({d}s out + {ref_video}s ref)"
    raise ValueError(f"Unknown model: {model}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", default="muse-video-2",
                        choices=["muse-video-2", "pixverse-v7-low", "pixverse-v7-std", "kling-4.5-28off", "kling-4.5-std", "happywan-low"])
    parser.add_argument("--duration", type=int, default=5, help="Output seconds per clip (default: 5)")
    parser.add_argument("--resolution", default="720p", choices=["480p", "720p", "1080p", "2k"])
    parser.add_argument("--ref-video", type=int, default=0, help="Total reference video seconds (default: 0)")
    parser.add_argument("--shots", type=int, default=1, help="Number of video shots (default: 1)")
    parser.add_argument("--keyframes", type=int, default=0, help="Nano Banana 3 2K keyframes at 4 cr each (default: 0)")
    parser.add_argument("--compare", action="store_true", help="Compare all models side by side for this duration/resolution")
    args = parser.parse_args()

    if args.compare:
        print(f"=== Dec 2026 AI Video Cost Comparison ({args.duration}s @ {args.resolution}, ref_video={args.ref_video}s) ===")
        for m in ("muse-video-2", "pixverse-v7-low", "pixverse-v7-std", "kling-4.5-28off", "kling-4.5-std", "happywan-low"):
            cr, note = estimate_clip(m, args.duration, args.resolution, args.ref_video)
            usd = Decimal(cr) * USD_PER_CREDIT_PACK
            print(f"  {m:16s} | {cr:5d} cr (${usd:6.3f}) | {note}")
        print("\nLive browser calculator (no login): https://storyqz.com/tools/kling-pixverse-muse-cost-calculator")
        return 0

    clip_cr, note = estimate_clip(args.model, args.duration, args.resolution, args.ref_video)
    vid_total = clip_cr * max(1, args.shots)
    kf_total = max(0, args.keyframes) * 4  # Nano Banana 3 Low-cost 2K = 4 cr
    total = vid_total + kf_total
    usd = Decimal(total) * USD_PER_CREDIT_PACK
    free_clips = math.floor(30 / max(1, clip_cr))
    print(f"Model:      {args.model} ({note})")
    print(f"Video:      {args.shots} shot(s) x {clip_cr} cr = {vid_total} cr")
    if kf_total:
        print(f"Keyframes:  {args.keyframes} x 4 cr (Nano Banana 3 2K) = {kf_total} cr")
    print(f"Total:      {total} credits (~${usd:.3f} at $5/1,000-cr pack)")
    print(f"Free Tier:  30 welcome credits cover {free_clips} clip(s) at this setting")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
