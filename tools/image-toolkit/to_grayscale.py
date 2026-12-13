"""Convert static PNG images to grayscale while preserving transparency."""

import argparse
from contextlib import suppress
import glob
import math
import os
from pathlib import Path
import re
import stat
import struct
import sys
from tempfile import NamedTemporaryFile

import numpy as np
from PIL import Image


METHODS = ("lab-lightness", "luminance", "luma", "hsl-lightness")
REC_709 = (0.2126, 0.7152, 0.0722)
OLDNAME = "{oldname}"
INVALID_FILENAME = re.compile(r'[<>:"/\\|?*\x00-\x1f]')
WINDOWS_DEVICE = re.compile(r"(?:CON|PRN|AUX|NUL|CONIN\$|CONOUT\$|(?:COM|LPT)[1-9¹²³])", re.IGNORECASE)


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("-d", "--source", required=True, help="Input PNG path or quoted glob")
    parser.add_argument("-t", "--target", required=True, help="Output directory")
    parser.add_argument("-name", "--name", default="{oldname}_grayscale", help="Output stem template")
    parser.add_argument("--method", choices=METHODS, default="lab-lightness")
    parser.add_argument("--brightness", type=float, default=1.0, help="Brightness multiplier")
    parser.add_argument("--contrast", type=float, default=1.0, help="Contrast multiplier")
    parser.add_argument("--gamma", type=float, default=1.0, help="Gamma correction exponent denominator")
    parser.add_argument("--overwrite", action="store_true", help="Replace existing output files")
    args = parser.parse_args()

    for name in ("brightness", "contrast", "gamma"):
        value = getattr(args, name)
        if not math.isfinite(value) or value < 0 or (name == "gamma" and value == 0):
            minimum = "greater than zero" if name == "gamma" else "at least zero"
            parser.error(f"--{name} must be finite and {minimum}")

    literal = args.name.replace(OLDNAME, "")
    if "{" in literal or "}" in literal:
        parser.error("--name only supports the {oldname} placeholder")
    try:
        output_name(args.name, "example")
    except ValueError as error:
        parser.error(str(error))
    return args


def output_name(template, stem):
    name = template.replace(OLDNAME, stem)
    if not name or name.endswith((".", " ")) or INVALID_FILENAME.search(name):
        raise ValueError(f"Invalid output filename stem: {name!r}")
    filename = name + ".png"
    if WINDOWS_DEVICE.fullmatch(filename.split(".", 1)[0].rstrip(" ")):
        raise ValueError(f"Reserved output filename: {filename!r}")
    return filename


def gray_values(rgb, method):
    if method == "hsl-lightness":
        return (rgb.max(axis=2) + rgb.min(axis=2)) / 2
    if method == "luma":
        return rgb @ REC_709

    linear = np.where(rgb <= 0.04045, rgb / 12.92, ((rgb + 0.055) / 1.055) ** 2.4)
    luminance = linear @ REC_709
    if method == "luminance":
        return np.where(
            luminance <= 0.0031308,
            12.92 * luminance,
            1.055 * luminance ** (1 / 2.4) - 0.055,
        )
    lightness = np.where(
        luminance <= 216 / 24389,
        (24389 / 27) * luminance,
        116 * np.cbrt(luminance) - 16,
    )
    return lightness / 100


def convert_image(source, args):
    if source.suffix.lower() != ".png" or not source.is_file():
        raise ValueError("Expected a PNG file")
    with source.open("rb") as stream:
        # Pillow may decode 16-bit RGB or RGBA into 8-bit modes. Check IHDR first.
        header = stream.read(25)
        if len(header) != 25 or header[:8] != b"\x89PNG\r\n\x1a\n" or header[12:16] != b"IHDR":
            raise ValueError("Invalid PNG header")
        if header[24] == 16:
            raise ValueError("16-bit PNGs are unsupported")
        stream.seek(0)
        with Image.open(stream, formats=("PNG",)) as image:
            if image.get_format_mimetype() == "image/apng":
                raise ValueError("Animated PNGs are unsupported")
            pixels = np.array(image.convert("RGBA"))

    gray = np.clip(gray_values(pixels[..., :3] / 255.0, args.method), 0.0, 1.0)
    gray = np.clip(gray * args.brightness, 0.0, 1.0)
    gray = np.clip((gray - 0.5) * args.contrast + 0.5, 0.0, 1.0)
    gray = gray ** (1.0 / args.gamma)
    pixels[..., :3] = np.rint(gray * 255).astype(np.uint8)[..., None]
    return Image.fromarray(pixels)


def path_identity(path):
    resolved = os.path.normcase(str(path.resolve()))
    try:
        info = path.stat()
    except FileNotFoundError:
        return {("path", resolved)}
    return {("path", resolved), ("file", info.st_dev, info.st_ino)}


def existing_output(destination):
    try:
        info = destination.lstat()
    except FileNotFoundError:
        return False
    if not stat.S_ISREG(info.st_mode):
        raise ValueError("Output exists and is not a regular file")
    return True


def save_image(image, destination, overwrite):
    if overwrite:
        stream = NamedTemporaryFile(dir=destination.parent, delete=False)
        temporary = Path(stream.name)
        try:
            with stream:
                image.save(stream, format="PNG")
            os.replace(temporary, destination)
        finally:
            temporary.unlink(missing_ok=True)
        return True

    try:
        stream = destination.open("xb")
    except FileExistsError:
        existing_output(destination)
        return False
    created = os.fstat(stream.fileno())
    try:
        with stream:
            image.save(stream, format="PNG")
    except BaseException:
        with suppress(OSError):
            if os.path.samestat(created, destination.lstat()):
                destination.unlink()
        raise
    return True


def report_failure(path, message):
    print(f"Failed {path}: {message}", file=sys.stderr)


def summarize(processed, skipped, failed):
    print(f"Processed: {processed} | Skipped: {skipped} | Failed: {failed}")
    return int(failed > 0)


def run_batch(args):
    source = Path(args.source)
    use_glob = not source.exists() and glob.has_magic(args.source)
    if use_glob:
        sources = sorted({Path(match) for match in glob.glob(args.source) if not Path(match).is_dir()})
    else:
        sources = [source] if source.exists() else []
    if not sources:
        report_failure(args.source, "No input files matched")
        return 1

    target = Path(args.target).resolve()
    suffix = args.name[len(OLDNAME):] if args.name.startswith(OLDNAME) else ""
    if OLDNAME in suffix:
        suffix = ""
    source_ids = set().union(*(path_identity(path) for path in sources))
    jobs = []
    output_ids = set()
    processed = skipped = failed = 0
    collision = False
    for path in sources:
        if use_glob and suffix and os.path.normcase(path.stem).endswith(os.path.normcase(suffix)):
            skipped += 1
            continue
        try:
            destination = target / output_name(args.name, path.stem)
            identities = path_identity(destination)
        except (OSError, ValueError, RuntimeError) as error:
            report_failure(path, error)
            failed += 1
            continue
        if identities & source_ids:
            report_failure(path, f"Output matches a selected source: {destination}")
        elif identities & output_ids:
            report_failure(path, f"Multiple inputs claim the output: {destination}")
        else:
            output_ids.update(identities)
            jobs.append((path, destination))
            continue
        failed += 1
        collision = True

    if collision:
        print("Batch stopped before writing any output files.", file=sys.stderr)
        return summarize(0, skipped + len(jobs), failed)

    if jobs:
        target.mkdir(parents=True, exist_ok=True)
    for path, destination in jobs:
        try:
            if existing_output(destination) and not args.overwrite:
                skipped += 1
                continue
            with convert_image(path, args) as image:
                if save_image(image, destination, args.overwrite):
                    processed += 1
                else:
                    skipped += 1
        except (OSError, ValueError, SyntaxError, struct.error, Image.DecompressionBombError) as error:
            report_failure(path, error)
            failed += 1
    return summarize(processed, skipped, failed)


def main():
    args = parse_args()
    try:
        return run_batch(args)
    except (OSError, RuntimeError) as error:
        report_failure("batch", error)
        return 1


if __name__ == "__main__":
    sys.exit(main())
