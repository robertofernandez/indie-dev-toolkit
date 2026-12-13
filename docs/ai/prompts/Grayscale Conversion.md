# ImageToolkit — First Utility: Grayscale Conversion

## Project context

IndieDevToolkit is an open-source, MIT-licensed repository containing practical utilities for game developers.

ImageToolkit is a collection of image processing and graphical asset preparation utilities.

In the future, ImageToolkit may evolve into a unified application with both a graphical user interface and a command-line interface.

However, this future vision is documentation only. Do not design or implement the future application architecture at this stage.

The current goal is to implement a simple, standalone Python script that converts a set of images to grayscale.

## Scope

Create the following files under `tools/image-toolkit/`:

- `to_grayscale.py`
- `requirements.txt`
- `README.md`

Update the root README.md to introduce ImageToolkit and its first utility.

Keep the implementation simple, readable and maintainable.

Do not introduce application layers, frameworks, plugin systems, packaging infrastructure, graphical interfaces or unnecessary abstractions.

Use standard Python libraries wherever possible, together with Pillow and NumPy.

## Command-line interface

The script must support the following usage:

```powershell
python to_grayscale.py -d "C:/sodhium/images/*.png" -t "C:/sodhium/images/" -name "{oldname}_locked"
```

Use argparse for command-line argument parsing.

Support the following arguments:

- `-d`, `--source`: source image path or glob pattern. Required.
- `-t`, `--target`: destination directory. Required.
- `-name`, `--name`: output filename template. Default: `{oldname}_grayscale`.
- `--method`: grayscale conversion method. Default: `lab-lightness`.
- `--brightness`: brightness multiplier. Default: 1.0.
- `--contrast`: contrast multiplier. Default: 1.0.
- `--gamma`: gamma correction. Default: 1.0.
- `--overwrite`: allow overwriting existing generated files. Disabled by default.

Support Windows and Linux paths.

Expand glob patterns internally so that the command works consistently across PowerShell, Command Prompt and Linux shells when the pattern is quoted.

## Output filename template

The `{oldname}` placeholder represents the original filename without its extension.

For example:

- Input: `treasure.png`
- Template: `{oldname}_locked`
- Output: `treasure_locked.png`

Preserve the PNG extension automatically.

Do not evaluate the filename template as Python code.

Reject invalid filename templates and prevent output paths from escaping the target directory.

## Grayscale conversion

Support the following methods:

- `lab-lightness`: CIELAB L* perceptual lightness mapped to the grayscale output range.
- `luminance`: relative luminance using linearized sRGB and Rec. 709 coefficients, followed by sRGB encoding.
- `luma`: weighted nonlinear RGB conversion using Rec. 709 coefficients.
- `hsl-lightness`: HSL Lightness, calculated from the maximum and minimum RGB channel values.

Use `lab-lightness` by default.

The primary goal is to preserve perceived visual detail when converting colorful game assets, such as achievement icons, to grayscale.

Do not apply blur, sharpening or other spatial transformations.

Support optional brightness, contrast and gamma adjustments.

Use neutral adjustment values by default.

Validate adjustment parameters and document their behavior.

## Image preservation

- Support PNG images.
- Preserve the original image dimensions.
- Preserve the alpha channel exactly, pixel-for-pixel.
- Produce grayscale RGB channels with identical values.
- Save the result as an RGBA PNG.
- Never flatten transparency against a background.
- Never resize or crop production images.
- Never modify or overwrite source images, even when `--overwrite` is enabled.
- Assume sRGB input and document this limitation.

## Batch processing

- Support individual images and glob patterns.
- Allow source and destination directories to be the same.
- Create the destination directory if it does not exist.
- Resolve the complete list of source files before starting processing.
- Detect and prevent source/output collisions.
- Avoid repeatedly processing previously generated files when using a recognizable output suffix.
- Skip existing output files unless `--overwrite` is explicitly provided.
- Report invalid or unreadable images without unnecessarily interrupting the remaining batch.
- Print a simple summary of processed, skipped and failed files.
- Return a nonzero exit code if processing failures occur.

## Documentation

Write all public documentation, source code, comments and command-line messages in English.

The ImageToolkit README must contain:

- A short project introduction.
- The future vision of a unified image processing application with CLI and GUI support.
- A clear statement that the current implementation consists of standalone utilities.
- Installation instructions.
- Command-line arguments.
- Usage examples.
- A brief explanation of the available grayscale conversion methods.
- An explanation of transparency preservation.
- Examples for generating disabled achievement icons.
- Known limitations.

Document the following installation command:

```powershell
pip install -r requirements.txt
```

Document the following usage examples:

```powershell
python to_grayscale.py -d "C:/images/*.png" -t "C:/images/" -name "{oldname}_locked"
```

```powershell
python to_grayscale.py -d "C:/images/*.png" -t "C:/images/locked/" -name "{oldname}_locked" --method lab-lightness --brightness 0.85 --contrast 1.10
```

Explain that the brightness and contrast values in the second example are suggested starting points for disabled achievement icons, not mandatory settings.

## Verification

Verify the implementation using temporary synthetic PNG images.

At minimum, verify:

- Grayscale conversion.
- Exact alpha channel preservation.
- Original image dimension preservation.
- Filename template substitution.
- Batch processing.
- Source and destination directories being the same.
- Source image protection.
- Overwrite protection.
- Repeated execution without generating `_locked_locked` files when using the `_locked` suffix.

Do not introduce a testing framework or CI infrastructure in this iteration.

## Implementation guidelines

Keep everything in a single Python script for now.

Separate argument parsing, image conversion and batch processing into readable Python functions, but do not create separate architectural layers or modules.

Do not implement future functionality.

Do not create placeholder files or directories for future functionality.

Do not overengineer.

After implementation, provide a short summary of the changes, verification results and the exact commands required to install and run the utility.