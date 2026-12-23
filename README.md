# AI Short Drama Prompts & December 2026 Multi-Model Video Benchmark

An open-source prompt library, reproducible multi-model pricing dataset, and practical shot-routing benchmark for **AI short dramas, vertical micro-series (9:16), anime shorts, music videos, and commercial films**.

Maintained by the team behind **[Story AI by StoryQZ](https://storyqz.com)** (online multi-model AI short drama & film studio — not affiliated with story.com or Fullstory's StoryAI).

> **December 23, 2026 Major Update (`v2026.12.23`)**: Added live verified 4-channel specs & exact pricing benchmarks for **ByteDance Seedance 2.6 (4K 10-bit H.265 · 35% Off from 203 cr / 4K 808 cr)** and **Seedance 2.6 Flash (from 50 cr / `$0.25` at 480p · 76 cr 720p · 163 cr 1080p 10-bit)** — including the **up to 30.5% reference-video reverse discount** and **audio-only references** — plus **5 One-Page AI Studios** and **10 Zero-Prompt AI Mini-Apps** ([Seedance 2.6 & Flash Deep Dive](./benchmarks/seedance-2-6-vs-flash-2027.md) · [Raw 4-Channel CSV](./data/seedance-2-6-pricing-2027.csv)).
>
> **Previous Update (`v2026.12.18`)**: Added live verified specs & exact credit/USD pricing benchmarks for **PixVerse V7 (60s · 2K · 40 refs)**, **Kling 4.5 Preview (45s · 480p Draft & 1080p)**, and **Meta Muse Video 2.0 (\$0.015/sec · 30s audio)**, plus our **6-test Nano Banana 3 8K & 0.56% pixel-drift benchmark** and a zero-dependency Python cost estimator CLI.

---

## December 2026 Headline Video Model Showdown (30s–60s Audio-Native)

All numbers below are verified against live production billing in December 2026 (at the standard \$5 = 1,000 credits pack rate, i.e. \$0.005/credit):

| Model | Maker | Max Single-Pass | Max Resolution | Multimodal Refs | Lowest 5s Cost | 30s / Max Cost | Key Advantage | Interactive Guide |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Seedance 2.6 (Flagship)** | ByteDance | **30s** (4–30s) | **Native 4K** (10-bit H.265) | **30 img + 10 vid + 10 audio-only** | **203 cr / \$1.02** (720p) · **502 cr** (1080p) · **808 cr / \$4.04** (4K) on Full-power 35% Off | 30s 4K: 4,843 cr (**3,460 cr w/ 5s ref, -28.6%!**) | **Native 4K 10-bit H.265, audio-only refs, 36% cheaper Full-power 35% Off & 29% ref-video reverse discount** | [Seedance 2.6 Online](https://storyqz.com/ai-models/seedance-2-6) · [vs 2.6 Flash](https://storyqz.com/compare/seedance-2-6-vs-seedance-2-6-flash) |
| **Seedance 2.6 Flash** | ByteDance | **30s** (4–30s) | **1080p** (10-bit H.265) + 480p/720p | **10 img + 5 vid + 5 audio-only** | **50 cr / \$0.25** (480p) · **76 cr / \$0.38** (720p) · **163 cr / \$0.82** (1080p 10-bit) | 30s 1080p: 978 cr (**680 cr w/ 5s ref, -30.5%!**) | **63%–75% cheaper than 2.6, 58% cheaper than 2.5; 12 clips per \$2.90 Pass; Flash->4K saves 70%+** | [Seedance 2.6 Flash](https://storyqz.com/ai-models/seedance-2-6-flash) · [4-Channel Calculator](https://storyqz.com/tools/seedance-2-6-and-flash-cost-calculator) |
| **PixVerse V7** | PixVerse | **60s** (3–60s) | **Native 2K** (480p–2K) | **30 img + 5 vid + 5 aud** | 36 cr / \$0.18 (480p) · 71 cr / \$0.36 (720p) · 142 cr / \$0.71 (1080p) · 267 cr / \$1.34 (2K) | 60s: 432 cr (480p) / 3,204 cr (2K) | **Longest continuous clip (60s), native 2K, and 0-surcharge reference videos on Low-cost Channel** | [PixVerse V7 Online](https://storyqz.com/ai-models/pixverse-v7) · [60s Pricing Guide](https://storyqz.com/guides/pixverse-v7-pricing-and-60s-reference-guide) |
| **Kling 4.5 Preview** | Kuaishou | **45s** (3–45s) | **1080p** (+ 480p Draft) | First + Last Frame (2 img, free) | **48 cr / \$0.24** (480p Draft) · **177 cr / \$0.89** (1080p Final) on Full-power 28% Off | 45s: 425 cr (480p) / 1,592 cr (1080p) | **73% cheaper 480p Draft iteration + strict First→Last Frame transitions + always-on audio** | [Kling 4.5 Preview](https://storyqz.com/ai-models/kling-4-5-preview) · [vs PixVerse V7](https://storyqz.com/compare/kling-4-5-preview-vs-pixverse-v7) |
| **Muse Video 2.0** | Meta | **30s** (4–30s) | **720p** | **1–10 ref images** (≤11 MB, free) | **15 cr / \$0.075** (flat **3 cr/s ≈ \$0.015/s**) | **30s: 90 cr (\$0.45!)** | **Lowest audio-native price floor; 30 free sign-up credits make two 5s clips free** | [Muse Video 2.0 Online](https://storyqz.com/ai-models/muse-video-2) · [Free Online Guide](https://storyqz.com/guides/how-to-use-muse-video-2-free-online) |
| **HappyWan (Wan 4.0)** | Alibaba | **45s** (2–45s) | **1080p** (480p/720p/1080p) | **70 total** (50 img + 10 vid + 10 aud) | 54 cr (480p) · 720p Full-power 47% Off (15s = 193 cr) | 45s: 483 cr (480p) | **Highest multimodal reference ceiling (70 inputs) + 47% Off 720p efficiency** | [HappyWan Online](https://storyqz.com/ai-models/happywan) · [vs PixVerse V7](https://storyqz.com/compare/pixverse-v7-vs-happywan) |
| **MAGI-2** | Sand AI | **30s** (4–30s) | **1080p** (fixed) | 10 img + 5 vid + 5 aud | Fixed 1080p + synced dialogue/SFX | Up to 30s 1080p | **Cinematic lighting & dialogue lip-sync blocking on a single 1080p channel** | [MAGI-2 Online](https://storyqz.com/ai-models/magi-2) |
| **Seedance 2.5** | ByteDance | **30s** (4–30s) | **1080p** | **30 ref images** + vid/aud | Multi-channel (480p–1080p) | Up to 30s 1080p | **Punchy 9:16 vertical short-drama pacing & large cast locking** | [Seedance 2.5 Online](https://storyqz.com/ai-models/seedance-2-5) · [vs Muse 2](https://storyqz.com/compare/muse-video-2-vs-seedance-2-5) |

- Full live comparison table (browser tool, no login): **[Kling 4.5, PixVerse V7 & Muse Video 2.0 Cost Calculator](https://storyqz.com/tools/kling-pixverse-muse-cost-calculator)**
- Complete 30s–60s decision guide: **[Best Long AI Video Models (30s–60s) Compared](https://storyqz.com/guides/best-long-ai-video-models-60s-comparison)**
- Raw pricing CSV: [`data/dec2026-video-pricing-benchmark.csv`](./data/dec2026-video-pricing-benchmark.csv)

---

## Verified Nano Banana 3 Six-Test Stress Benchmark (Dec 2026)

We ran a six-part live stress test on **Google Nano Banana 3** (Low-cost Channel: 3 cr 1K, 4 cr 2K, **5 cr ≈ \$0.025 for 4K & 8K**, 14 free ref images) inside Story AI and published every measured output:

| Stress Test | Measured Result | Cost in Story AI | Video Walkthrough |
| :--- | :--- | :--- | :--- |
| **1. Surgical Single-Object Swap** (32-can cooler shelf) | **0.56% measured outside pixel drift** (`>20/255` delta outside edit mask) | 4 credits (2K) | [Watch 4-min Stress Test on YouTube](https://www.youtube.com/watch?v=CPPylZXTsnE) |
| **2. Glass & Chrome Reflection Physics** | Accurate window & curved chrome specular updates during cup swap | 4 credits (2K) | [Nano Banana 3 Benchmark](./benchmarks/nano-banana-3-dec2026.md) |
| **3. True Transparent Layer Decomposition** | Split perfume still-life into **4 real `2720×1530` RGBA PNG layers** + clean inpainted background | 8 cr/returned layer (2K) | [Layer Decomposition Guide](https://storyqz.com/ai-models/nano-banana-3-layer-decomposition) |
| **4. One Photo → 4 Locked Camera Angles** | Consistent character & set geometry across 4 distinct angles | 16 credits (4 × 2K) | [Nano Banana 3 Online](https://storyqz.com/ai-models/nano-banana-3) |
| **5. One Scene → 4 Cinema Relighting Setups** | Daylight / neon noir / golden hour / studio relighting with locked composition | 16 credits (4 × 2K) | [8K Cost Calculator](https://storyqz.com/tools/nano-banana-3-prompt-and-cost-calculator) |
| **6. 66.6 MP 8K Master → 5 Native 1080p Cutouts** | **`10,880 × 6,120` (66.6 MP)** single 8K frame cropped into 5 native 1080p shots + animated in HappyWan 47% Off | **5 credits (~\$0.025!)** | [Full Benchmark Write-Up](./benchmarks/nano-banana-3-dec2026.md) |

Full reproducible report: [`benchmarks/nano-banana-3-dec2026.md`](./benchmarks/nano-banana-3-dec2026.md)

---

## Full 2026 AI Video, Image & Audio Model Routing Matrix

| Model | Type | Best Shot Roles in Short Dramas | Native Audio / Lip Sync | Reference Guide |
| :--- | :--- | :--- | :--- | :--- |
| **PixVerse V7** | Video | **3–60s continuous**, **native 2K**, 30 img + 5 vid + 5 aud refs, 0-surcharge ref videos on Low-cost | Toggleable (same price) | [PixVerse V7](https://storyqz.com/ai-models/pixverse-v7) · [vs v6](https://storyqz.com/compare/pixverse-v7-vs-pixverse-v6) |
| **Kling 4.5 Preview** | Video | **3–45s continuous**, 480p Draft → 1080p Final, strict First+Last Frame, 28% Off channel | Always on (0 surcharge) | [Kling 4.5 Preview](https://storyqz.com/ai-models/kling-4-5-preview) · [vs Kling 4.0](https://storyqz.com/compare/kling-4-5-preview-vs-kling-4-0) |
| **Muse Video 2.0** | Video | **4–30s 720p audio video at 3 cr/s (\$0.015/s)**, 1–10 ref images (≤11 MB free) | Always on (0 surcharge) | [Muse Video 2.0](https://storyqz.com/ai-models/muse-video-2) · [Free Guide](https://storyqz.com/guides/how-to-use-muse-video-2-free-online) |
| **HappyWan (Wan 4.0)** | Video | **2–45s single-pass**, up to **70 multimodal references**, 480p/720p/1080p | Native audio (same price) | [HappyWan](https://storyqz.com/ai-models/happywan) · [vs Seedance 2.5](https://storyqz.com/compare/happywan-vs-seedance-2-5) |
| **MAGI-2** | Video | Cinematic narrative continuity (4–30s fixed 1080p), dramatic dialogue & lighting | Native audio (same price) | [MAGI-2](https://storyqz.com/ai-models/magi-2) |
| **Seedance 2.5** | Video | Multi-subject choreography, vertical 9:16 micro-drama pacing, 30 ref images | Supported | [Seedance 2.5](https://storyqz.com/ai-models/seedance-2-5) |
| **Kling 4.0** | Video | Multi-reference action sequences (10 img + video refs), cloth/water physics | Supported | [Kling 4.0](https://storyqz.com/ai-models/kling-4-0) · [vs MAGI-2](https://storyqz.com/compare/kling-4-0-vs-magi-2) |
| **Gemini Omni Video** | Video | Up to 4K reference-guided video generation, editing & extension | Native audio | [Gemini Omni Video](https://storyqz.com/ai-models/gemini-omni-video) |
| **Grok Imagine Video** | Video / Image | Fast concept iteration, stylized sci-fi sequences, punchy hooks (up to 30s) | Native audio | [Grok Imagine](https://storyqz.com/ai-models/grok-imagine) |
| **Wan 3.0 & HappyHorse 1.1** | Video | Cost-efficient B-roll, stylized Asian drama & expressive anime motion | Supported | [Wan 3.0](https://storyqz.com/ai-models/wan-3-0) · [HappyHorse 1.1](https://storyqz.com/ai-models/happyhorse-1-1) |
| **Nano Banana 3** | Image | 1K–8K (66.6 MP for 5 cr), 14 free refs, 14 ratios (incl. 8:1), surgical 0.56% drift edits | — | [Nano Banana 3](https://storyqz.com/ai-models/nano-banana-3) · [Layer Split](https://storyqz.com/ai-models/nano-banana-3-layer-decomposition) |
| **GPT Image 2.6** | Image | Strict compositional layout, multi-object props, legible signs & packaging | — | [GPT Image 2.6](https://storyqz.com/ai-models/gpt-image-2-6) · [vs Nano Banana 3](https://storyqz.com/compare/nano-banana-3-vs-gpt-image-2-6) |
| **Midjourney V8.1 & Seedream 5.5** | Image | Painterly atmosphere, editorial portraits, stylized drama posters | — | [Midjourney V8.1](https://storyqz.com/ai-models/midjourney-v8-1) · [Seedream 5.5](https://storyqz.com/ai-models/seedream-5-5) |
| **Doubao-Seed-Audio-1.5** | Audio | 6-min multi-voice audio dramas, video Foley, **30-lang dubbing (~\$0.72/min)** & 6-stem split | Native speech + SFX + SRT | [Seed Audio 1.5](https://storyqz.com/ai-models/seed-audio-1-5) · [vs ElevenLabs](https://storyqz.com/compare/seed-audio-1-5-vs-elevenlabs) |

Full structured CSV: [`data/models-2026-matrix.csv`](./data/models-2026-matrix.csv)

---

## Zero-Dependency Python Episode & Clip Cost Estimator

Run our exact December 2026 credit/USD estimator right from your terminal (Python 3.9+, zero third-party packages):

```bash
# Compare a 10-second 720p clip across Muse Video 2.0, PixVerse V7 (with 15s ref video!), and Kling 4.5 Preview:
python3 scripts/estimate_episode_cost.py --compare --duration 10 --resolution 720p --ref-video 15

# Price a 6-shot vertical episode using Muse Video 2.0 (3 cr/s) + Nano Banana 3 2K keyframes:
python3 scripts/estimate_episode_cost.py --model muse-video-2 --duration 5 --shots 6 --keyframes 6
```

Prefer an interactive browser calculator with zero login? Use **[storyqz.com/tools/kling-pixverse-muse-cost-calculator](https://storyqz.com/tools/kling-pixverse-muse-cost-calculator)**.

---

## Multi-Shot Storyboard Prompt Framework

Every prompt in [`prompts/short-drama-storyboards.json`](./prompts/short-drama-storyboards.json) uses a 5-part locked structure to minimize cross-shot identity drift:

```text
[CHARACTER LOCK]: Fixed age, hair, wardrobe, and distinctive accessory repeated verbatim in every shot
[SHOT & LENS]: Framing (ECU / MCU / Wide), focal length (35mm / 85mm), camera move (slow push-in / whip pan / locked tripod)
[ACTION BEAT]: Single clear physical action lasting 4–5 seconds (or timestamped beats for 30–60s single-pass takes)
[LIGHTING & PALETTE]: Consistent time-of-day and color temperature across the entire scene
[AUDIO / SUBTITLE CUE]: Quoted spoken line + ambient SFX cue continuing to the final frame
```

### Real Monetization & Episode Receipts (Video Case Studies)
- **[3 Insane Ways to Monetize AI Short Dramas in 2027 (Full Workflow & \$0.99 Receipt)](https://www.youtube.com/watch?v=kVOrQaFXoqE)** — Live 15s luxury perfume brand drama built for \$0.99 inside Story AI.
- **[I Tested the Craziest Use Cases for Nano Banana 3 (8K for \$0.025!)](https://www.youtube.com/watch?v=CPPylZXTsnE)** — All 6 verified stress tests + HappyWan 47% Off live animation.

---

## Try All Models in One Storyboard Canvas

- **Online Studio**: **[Story AI by StoryQZ (`storyqz.com`)](https://storyqz.com)** — Turn one line, a script, a song, or a reference video into a complete storyboard + AI Editing Desk with 140+ voices, lip sync, and Suno V6 music.
- **Free Start**: **30 free sign-up credits** (enough for **two 5s Muse Video 2.0 720p audio videos** OR **six 8K Nano Banana 3 images**), **+50 first-image activation bonus**, commercial rights, **no watermark**, and automatic credit refunds on failed runs ([Pricing](https://storyqz.com/pricing)).
- **5 Dedicated One-Page AI Studios**: [Viral Video Remix](https://storyqz.com/viral-video-remix) · [AI Script to Video](https://storyqz.com/ai-script-to-video) · [AI Image Generator](https://storyqz.com/ai-image-generator) · [AI Video Generator](https://storyqz.com/ai-video-generator) · [AI Audio & Music (140+ TTS + Seed Audio 1.5 + Suno V6)](https://storyqz.com/ai-audio-generator)
- **10 Zero-Prompt AI Mini-Apps**: [Clothes Changer](https://storyqz.com/apps/ai-clothes-changer) · [Video Character Swap](https://storyqz.com/apps/video-character-swap) · [30-Language Video Translator](https://storyqz.com/apps/ai-video-translator) · [AI Product Photography](https://storyqz.com/apps/ai-product-photography) · [Face Swap](https://storyqz.com/apps/face-swap) · [Camera Angles](https://storyqz.com/apps/camera-angles) · [8K Upscaler & RGBA Cutout](https://storyqz.com/apps/ai-image-upscaler) · [Anime Video](https://storyqz.com/apps/ai-anime-video-generator) · [Video Transitions](https://storyqz.com/apps/video-transitions) · [AI Headshot Generator](https://storyqz.com/apps/ai-headshot-generator) ([Mini-Apps Hub](https://storyqz.com/apps))
- **Free Login-Free Tools**: [Seedance 2.6 & Flash 4-Channel Calculator](https://storyqz.com/tools/seedance-2-6-and-flash-cost-calculator) · [Kling 4.5 / PixVerse V7 / Muse 2 Calculator](https://storyqz.com/tools/kling-pixverse-muse-cost-calculator) · [Nano Banana 3 8K Calculator](https://storyqz.com/tools/nano-banana-3-prompt-and-cost-calculator) · [AI Video Model Comparison](https://storyqz.com/tools/ai-video-model-comparison) · [Episode Cost Calculator](https://storyqz.com/tools/ai-video-cost-calculator)

## License

MIT License — free to use, adapt, cite, and commercialize in your own films, benchmarks, and applications.
