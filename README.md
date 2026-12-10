# AI Short Drama Prompts & 2026 Multi-Model Video Benchmark

A curated, open-source prompt library, multi-shot storyboard dataset, and practical model-routing guide for producing **AI short dramas, vertical micro-series (9:16), anime shorts, music videos, and product films**.

Maintained by the team behind **[Story AI by StoryQZ](https://storyqz.com)** (online multi-model AI short drama & film studio — not affiliated with story.com or Fullstory's StoryAI).

---

## Why This Repo Exists

Most AI video prompt lists only cover single 5-second clips. Real short dramas require:
1. **Cross-shot character & costume consistency** across 6–15 cuts
2. **Model routing per shot** (e.g., dialogue close-ups vs. fast action physics vs. stylized anime transitions)
3. **Predictable per-episode production cost** and lip-sync/audio alignment

This repository collects reusable multi-shot storyboard templates (`prompts/short-drama-storyboards.json`) and a structured 2026 model capability matrix (`data/models-2026-matrix.csv`) so creators and developers can test prompts side by side.

---

## 2026 AI Video & Image Model Routing Matrix

| Model | Type | Best Shot Roles in Short Dramas | Native Audio / Lip Sync | Reference Guide |
| :--- | :--- | :--- | :--- | :--- |
| **HappyWan (Wan 4.0)** | Video | **2–45s continuous single-pass scenes**, up to **70 multimodal references** (50 images + 10 videos + 10 audio), 480p/720p/1080p | Native audio (same price on/off) | [HappyWan Guide](https://storyqz.com/ai-models/happywan) · [vs Seedance 2.5](https://storyqz.com/compare/happywan-vs-seedance-2-5) |
| **Doubao-Seed-Audio-1.5** | Audio | **6-min multi-voice audio dramas**, video-to-audio Foley, **30-language video dubbing (~$0.72/min)** & **prompt 6-stem separation** | Native speech + SFX + score + SRT | [Seed Audio 1.5 Guide](https://storyqz.com/ai-models/seed-audio-1-5) · [vs ElevenLabs](https://storyqz.com/compare/seed-audio-1-5-vs-elevenlabs) |
| **MAGI-2** | Video | Cinematic narrative continuity (4–30s 1080p), dramatic lighting, realistic camera blocking | Native audio (same price on/off) | [MAGI-2 Guide](https://storyqz.com/ai-models/magi-2) |
| **Seedance 2.5** | Video | Smooth multi-subject choreography, vertical 9:16 micro-drama pacing, dynamic motion | Supported (channel-dependent) | [Seedance 2.5 Guide](https://storyqz.com/ai-models/seedance-2-5) |
| **Kling 4.0** | Video | Action sequences, cloth/water physics, expressive facial acting in close-ups | Supported | [Kling 4.0 vs MAGI-2](https://storyqz.com/compare/kling-4-0-vs-magi-2) |
| **Veo 3.1** | Video | Photorealistic establishing shots, natural environmental lighting, synced ambiance | Native audio | [Gemini Omni vs Veo 3.1](https://storyqz.com/compare/gemini-omni-vs-veo-3-1) |
| **Gemini Omni Video** | Video | Multimodal reference-guided storytelling, tight prompt adherence | Native audio | [Gemini Omni Video Guide](https://storyqz.com/ai-models/gemini-omni-video) |
| **Grok Imagine** | Video / Image | Fast concept iteration, stylized surreal/sci-fi sequences, punchy social hooks | Paired | [Grok Imagine vs Seedance 2.5](https://storyqz.com/compare/grok-imagine-vs-seedance-2-5) |
| **Wan 2.7** | Video | Cost-efficient B-roll, atmospheric transitions, stylized Asian drama aesthetics | Paired | [AI Models Catalog](https://storyqz.com/ai-models) |
| **HappyHorse 1.1** | Video | High-energy stylized character motion, punchy short-form comedy & anime | Paired | [HappyHorse 1.1 Guide](https://storyqz.com/ai-models/happyhorse-1-1) |
| **Nano Banana 3** | Image | 1K–8K production keyframes, 14-image character lock, 14 ratios (incl. 8:1 / 1:8 strips), surgical edits | — | [Nano Banana 3 Online](https://storyqz.com/ai-models/nano-banana-3) |
| **Nano Banana 3 Layer Decomposition** | Image Tool | Single-pass split of any PNG/JPG into clean inpainted background + separate transparent RGBA PNG layers (1K–8K) | — | [Layer Decomposition](https://storyqz.com/ai-models/nano-banana-3-layer-decomposition) |
| **Nano Banana 2.1** | Image | Consistent character turnaround sheets, crisp first-frame keyframes | — | [Nano Banana 2.1 Guide](https://storyqz.com/ai-models/nano-banana-2-1) |
| **Seedream 5.5** | Image | Editorial portrait keyframes, dramatic poster frames, typography-aware stills | — | [Seedream 5.5 vs Nano Banana 2.1](https://storyqz.com/compare/seedream-5-5-vs-nano-banana-2-1) |
| **GPT Image 2** | Image | Strict compositional layout, multi-object props, readable on-screen signs/text | — | [GPT Image 2 Guide](https://storyqz.com/ai-models/gpt-image-2) |
| **Qwen Image 3.0** | Image | Bilingual Chinese/English poster text, high-detail stylized & anime keyframes | — | [Qwen Image 3.0 Guide](https://storyqz.com/ai-models/qwen-image-3-0) |

Full structured CSV: [`data/models-2026-matrix.csv`](./data/models-2026-matrix.csv)

---

## Multi-Shot Storyboard Prompt Framework

To minimize identity drift across shots, every prompt in [`prompts/short-drama-storyboards.json`](./prompts/short-drama-storyboards.json) follows a 5-part locked structure:

```text
[CHARACTER LOCK]: Fixed age, hair, wardrobe, and distinctive accessory repeated verbatim in every shot
[SHOT & LENS]: Framing (ECU / MCU / Wide), focal length (35mm / 85mm), camera move (slow push-in / whip pan / locked tripod)
[ACTION BEAT]: Single clear physical action lasting 4–5 seconds (avoid packing 3 plot events into 1 clip)
[LIGHTING & PALETTE]: Consistent time-of-day and color temperature across the entire scene
[AUDIO / SUBTITLE CUE]: Spoken line + ambient SFX cue for lip sync and timeline assembly
```

### Included Storyboard Packs (10 Complete Multi-Shot Templates)

1. **Vertical Revenge Micro-Drama (9:16)** — Boardroom betrayal reveal in 6 shots (`Nano Banana 2.1` keyframes + `Seedance 2.5` / `Kling 4.0`)
2. **Cyberpunk Rain Noir Thriller (16:9)** — Memory-broker alley ambush in 6 shots (`MAGI-2` + `Veo 3.1`)
3. **Anime Isekai Opening Teaser (16:9)** — Guild hall awakening & portal burst (`Qwen Image 3.0` + `HappyHorse 1.1`)
4. **Romantic Rain Cliffhanger (9:16)** — Train platform farewell with eye-line match (`Seedream 5.5` + `Kling 4.0`)
5. **High-Conversion E-Commerce Fragrance Film (9:16)** — Macro glass condensation to lifestyle reveal (`GPT Image 2` + `Veo 3.1`)
6. **Sci-Fi Orbital Rescue (16:9)** — Helmet HUD reflection & zero-gravity tether grab (`Gemini Omni Video` + `MAGI-2`)
7. **30-Second Comedy Plot Twist (9:16)** — Job interview expectation vs. reality cut (`Grok Imagine` + `Seedance 2.5`)
8. **Historical Wuxia Rooftop Duel (16:9)** — Lantern mist & sword silhouette choreography (`Kling 4.0` + `MAGI-2`)
9. **Indie Synthwave Music Video Loop (16:9)** — Night highway convertible to neon stage (`Grok Imagine` + `Veo 3.1`)
10. **SaaS / Mobile App Narrative Ad (9:16)** — Relatable founder chaos to one-click workflow payoff (`GPT Image 2` + `Seedance 2.5`)

---

## Quick Episode Cost Formula (6-Shot Micro-Episode)

A typical 30-second, 6-shot short drama episode requires:
- **6 Keyframe Images (1K)** — locks character face, outfit, and lighting before animating
- **6 Video Clips (4–5s each)** — image-to-video generation using the locked keyframes
- **Voiceover, Lip Sync & Music** — multi-character dubbing + background score + burned-in captions

Using low-cost channel benchmarks (see the detailed breakdown in [How Much Does an AI Short Drama Cost?](https://storyqz.com/guides/ai-short-drama-cost)):
- **Storyboard Keyframes**: 6 × 1K stills (e.g., GPT Image 2 / Nano Banana Pro)
- **Video Clips**: 6 × 4s clips (e.g., Seedance 2.0 Mini / fast channels for drafts, upgrading hero shots to MAGI-2, Seedance 2.5, Kling 4.0, or Veo 3.1)
- **Tip**: Draft all 6 shots on a fast/low-cost video tier first to validate pacing and lip-sync timing, then only re-render the 2 hero shots on flagship models. This typically cuts episode credit spend by **55%–70%**.

---

## Try All Models in One Storyboard Canvas

Want to test these exact storyboards without juggling 6 separate subscriptions?

- **Online Studio**: [Story AI by StoryQZ (`storyqz.com`)](https://storyqz.com) — AI agent turns one line, a script, a song, or a reference video into a full storyboard canvas + AI Editing Desk with 140+ voices, lip sync, and Suno music.
- **Free Tier**: 30 sign-up credits, access to all models, commercial use, **no watermark**, and automatic credit refunds on failed generations ([Pricing](https://storyqz.com/pricing)).
- **Key Workflows**: [Nano Banana 3 (8K & 14 Refs)](https://storyqz.com/ai-models/nano-banana-3) · [Nano Banana 3 Layer Decomposition](https://storyqz.com/ai-models/nano-banana-3-layer-decomposition) · [Free Nano Banana 3 Cost Calculator](https://storyqz.com/tools/nano-banana-3-prompt-and-cost-calculator) · [HappyWan 45s AI Video](https://storyqz.com/ai-models/happywan) · [Doubao-Seed-Audio-1.5](https://storyqz.com/ai-models/seed-audio-1-5) · [30-Language AI Video Translator](https://storyqz.com/ai-video-translator)

---

## Contributing

Pull requests are welcome! To contribute a new storyboard template or model benchmark row:
1. Follow the 5-part `[CHARACTER LOCK]` schema in `prompts/short-drama-storyboards.json`.
2. Include exact model version names, aspect ratio (`9:16` or `16:9`), and any observed failure modes (hand distortion, text drift, lip-sync lag).

## License

MIT License — free to use, adapt, and commercialize in your own films, apps, and datasets.
