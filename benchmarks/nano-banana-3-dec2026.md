# Google Nano Banana 3 — December 2026 Six-Test Stress Benchmark

- **Date**: December 16, 2026
- **Platform**: [Story AI by StoryQZ](https://storyqz.com/ai-models/nano-banana-3) (Low-cost Channel & Layer Decomposition)
- **Full 4-Minute Video Evidence**: [I Tested the Craziest Use Cases for Nano Banana 3 (8K for \$0.025!)](https://www.youtube.com/watch?v=CPPylZXTsnE)
- **Live Cost Calculator (No Login)**: [Nano Banana 3 8K & Layer Calculator](https://storyqz.com/tools/nano-banana-3-prompt-and-cost-calculator)

## Summary of Measured Findings

| # | Stress Test | Resolution & Channel | Measured Outcome | Credits (USD Pack) |
| :-: | :--- | :--- | :--- | :--- |
| 1 | **Surgical Single-Can Swap** (32-drink Japanese convenience cooler) | 2K Low-cost | **0.56% outside pixel drift** (`>20/255` RGB delta outside target mask); 31 surrounding labels & shelf lighting stayed locked | 4 cr (\$0.020) |
| 2 | **Object Removal & Replacement with Reflections** | 2K Low-cost | Glass window specular highlight and curved chrome toaster reflection updated coherently to match removed/swapped cup | 4 cr (\$0.020) |
| 3 | **True Transparent Layer Decomposition** | 2K (`2720×1530`) Layer Tool | Single pass returned **4 genuine RGBA PNG layers** (clean inpainted studio backdrop + separate transparent bottle, cap/label, and floral/foreground layers) | 8 cr/layer (unused held layers auto-refunded) |
| 4 | **One Reference Photo → 4 Camera Angles** | 2K Low-cost × 4 | Wide establishing, low-angle hero, over-the-shoulder, and tight 85mm close-up preserved wardrobe, facial geometry, and lighting | 16 cr (\$0.080) |
| 5 | **One Scene → 4 Cinema Relighting Setups** | 2K Low-cost × 4 | Daylight, rainy neon noir, golden-hour rim light, and clinical studio softbox rendered without shifting subject pose | 16 cr (\$0.080) |
| 6 | **One 8K Master Frame → 5 Native 1080p Cutouts + Video** | **8K (`10,880 × 6,120` · 66.6 MP)** Low-cost + HappyWan 47% Off 720p | Five sharp native `1920×1080` camera crops extracted from a single 8K master still with zero upscaling blur, then animated live into a 15s 720p clip | **5 cr (\$0.025)** for 8K still + 193 cr (15s HappyWan 47% Off) |

## Reproducible Pixel-Drift Check Methodology (Test 1)

1. Generate the baseline 2K cooler shelf with 32 distinct beverage cans (`Nano Banana 3 - Low-cost Channel`, 4 credits).
2. Run a single targeted edit prompt swapping only the center can while instructing all surrounding cans, price tags, and glass reflections to remain untouched.
3. Compute per-pixel max channel absolute difference `max(|dR|, |dG|, |dB|) > 20` across all pixels strictly outside the center-can bounding box.
4. Measured drift ratio outside the edited can region: **0.56%**.

## Credit Economics at a Glance

- **Low-cost Channel**: `1K = 3 cr (\$0.015)` · `2K = 4 cr (\$0.020)` · `4K = 5 cr (\$0.025)` · **`8K = 5 cr (\$0.025)`**
- **Reference Images**: Up to **14 reference images** cost **0 extra credits**.
- **Free Trial Mileage**: Story AI's 30 free sign-up credits generate up to **10 1K images** or **6 full 8K (66.6 MP) images** watermark-free with commercial rights.
