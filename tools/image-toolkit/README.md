# ImageToolkit

ImageToolkit provides image processing utilities for game assets. Its first utility converts PNGs to grayscale in batches, for example to prepare locked achievement icons and disabled UI assets.

ImageToolkit currently consists of standalone utilities. A future unified application could provide both a CLI and a GUI.

## Installation

Use Python 3.10 or later. From the repository root, run:

```powershell
cd tools/image-toolkit
pip install -r requirements.txt
```

## Usage

Convert achievement icons and save the disabled variants beside the originals:

```powershell
python to_grayscale.py -d "C:/images/*.png" -t "C:/images/" -name "{oldname}_locked"
```

Save the disabled icons in a separate folder with tonal adjustments:

```powershell
python to_grayscale.py -d "C:/images/*.png" -t "C:/images/locked/" -name "{oldname}_locked" --method lab-lightness --brightness 0.85 --contrast 1.10
```

Brightness `0.85` and contrast `1.10` are suggested starting points for disabled achievement icons. Adjust them to suit the artwork.

Quote glob patterns so the script can expand them consistently across PowerShell, Command Prompt, and Linux shells. On Linux, use a path such as `/home/alex/images/*.png`.

| Argument | Behavior |
| --- | --- |
| `-d`, `--source` | Required input PNG path or glob pattern. |
| `-t`, `--target` | Required output directory. The script creates it as needed. |
| `-name`, `--name` | Output stem template. Defaults to `{oldname}_grayscale`. `{oldname}` expands to the original stem, and the script adds `.png`. |
| `--method` | Grayscale method. Defaults to `lab-lightness`. |
| `--brightness` | Multiplier from zero upward. Defaults to `1.0`. |
| `--contrast` | Multiplier from zero upward, around the midpoint of the grayscale range. Defaults to `1.0`. |
| `--gamma` | Positive gamma value. Defaults to `1.0`. Values above one brighten midtones, and values below one darken them. |
| `--overwrite` | Replace existing output files outside the source selection. Existing outputs are skipped by default. |

Adjustments must be finite. The script applies brightness, contrast, and gamma in that order. It clamps the result after brightness and contrast, then applies the gamma exponent `1 / gamma` before rounding to 8 bits.

When a template puts a literal suffix after `{oldname}`, glob matches with that suffix are skipped as conversion inputs. Every glob match still counts for collision checks. If an output name matches any selected file, the batch exits with an error before writing. To rerun the first example, select the original `treasure.png` directly or use a glob that excludes the `_locked` variants. Add `--overwrite` if you want to regenerate those outputs. The script reports processed, skipped, and failed files. A processing failure produces a nonzero exit status.

## Grayscale methods

| Method | Calculation |
| --- | --- |
| `lab-lightness` | Maps perceptual CIELAB lightness (L*) to the grayscale range. |
| `luminance` | Linearizes sRGB, computes relative luminance with Rec. 709 weights, and encodes the result as sRGB. |
| `luma` | Applies the Rec. 709 weights directly to the encoded RGB values. |
| `hsl-lightness` | Averages the highest and lowest RGB values at each pixel. |

## Transparency and limitations

Outputs are 8-bit RGBA PNGs with matching red, green, and blue values. The script keeps the original dimensions and copies alpha values pixel-for-pixel, including transparency decoded from a palette or PNG transparency key. Fully opaque inputs receive an opaque alpha channel.

The utility supports static PNGs up to 8 bits per channel. Animated PNGs and 16-bit PNGs are rejected. The utility assumes sRGB input and does not apply embedded color profiles or copy input metadata.
