import os
import re
import hashlib
from pathlib import Path
from PIL import Image, ImageFile

# ============================================================
# PVGames 2.5D Downscaler Script
# ============================================================
#
# PURPOSE
# This script downscales PNG assets by 0.6875.
#
# That means:
#
#     64 px → 44 px
#
# This is the reverse direction of the previously tested
# upscaler, which scaled:
#
#     64 px → 88 px
#
# IMPORTANT DISCLAIMER
# The upscaler version of this script has been tested for
# scaling PVGames-style assets to an 88 px base tile size/ratio.
#
# This downscaler version has NOT been fully tested yet.
#
# It should correctly resize PNG files mathematically, but some
# PVGames 2.5D assets, sprite sheets, offsets, animations, shadows,
# tile alignments, or object placements may still need further
# modification to work well in ClassicUO, UO Fiddler, CentrED#,
# ServUO, ModernUO, or related Ultima Online-style pipelines.
#
# In other words:
#
# - The resulting assets should become compatible in pixel size/ratio.
# - Some assets may work with little or no further modification.
# - Some assets, especially sprite sheets or complex objects, may need
#   additional editing, slicing, offset adjustment, or import work.
#
# EXPECTED FOLDER STRUCTURE
# This script is intended to be placed in the root folder containing
# unzipped PVGames 2.5D asset folders.
#
# The folder structure should ideally be cleaned up first.
#
# Recommended cleanup:
#
# 1. Clean folder names
#    Example:
#       PVG_NaturePackVol1
#    becomes:
#       Nature Pack Vol 1
#
# 2. Remove redundant nested folders
#    Some raw unzipped PVGames folders contain another duplicate folder
#    inside themselves. For example:
#
#       Characters Vol 1/Characters Vol 1/content_here
#
#    This should become:
#
#       Characters Vol 1/content_here
#
# 3. Remove extra documentation files
#    Optional, but cleaner. Files such as .docx, readme files, or extra
#    text documents do not matter for this script because it only processes
#    PNG files.
#
# 4. Place this script in the cleaned root folder
#
# If one buys and downloads the PVGames 2.5D assets, unzips all of them,
# cleans up the folder structure as described above, and runs this script,
# it should recursively downscale the PNG files by 0.6875.
#
# The goal is to make the assets, at least in pixel size/ratio, closer to
# compatibility with ClassicUO, UO Fiddler, and CentrED# workflows.
#
# ONLY USE THIS WITH PVGAME ASSETS IF YOU HAVE BOUGHT THEM OFF ITCH.IO 
#
# ============================================================

# Allows Pillow to handle some imperfect PNG files
ImageFile.LOAD_TRUNCATED_IMAGES = True

# === CONFIG ===
SCALE_FACTOR = 44 / 64
OUTPUT_FOLDER_NAME = "PVGames44"

PREFIX = "PVGames_"
SUFFIX = "_44"

# Nearest-neighbor keeps pixel art crisp
RESAMPLE_MODE = Image.NEAREST

# Base folder is wherever this script is located
BASE_FOLDER = Path(__file__).resolve().parent
OUTPUT_ROOT = BASE_FOLDER / OUTPUT_FOLDER_NAME

# Create output folder
OUTPUT_ROOT.mkdir(exist_ok=True)


def clean_name(name: str) -> str:
    """
    Makes names friendlier for Godot and file paths.
    Spaces and unusual characters become underscores.
    """
    name = name.strip()
    name = re.sub(r"\s+", "_", name)
    name = re.sub(r"[^A-Za-z0-9_\-]", "_", name)
    name = re.sub(r"_+", "_", name)
    return name.strip("_")


def add_prefix_suffix(name: str) -> str:
    cleaned = clean_name(name)

    if not cleaned.startswith(PREFIX):
        cleaned = PREFIX + cleaned

    if not cleaned.endswith(SUFFIX):
        cleaned = cleaned + SUFFIX

    return cleaned


def short_hash(text: str) -> str:
    """
    Deterministic short hash in case two renamed files collide.
    Same input path always gives same hash.
    """
    return hashlib.sha1(text.encode("utf-8")).hexdigest()[:8]


def renamed_relative_folder(relative_parent: Path) -> Path:
    """
    Renames every folder in the relative path.
    Example:
    Characters Vol 1/Walk
    becomes:
    PVGames_Characters_Vol_1_44/PVGames_Walk_44
    """
    new_parts = [add_prefix_suffix(part) for part in relative_parent.parts]
    return Path(*new_parts) if new_parts else Path()


def make_output_path(input_path: Path) -> Path:
    relative_path = input_path.relative_to(BASE_FOLDER)

    # Rename folders
    new_relative_folder = renamed_relative_folder(relative_path.parent)
    output_folder = OUTPUT_ROOT / new_relative_folder
    output_folder.mkdir(parents=True, exist_ok=True)

    # Rename file
    original_stem = input_path.stem
    new_stem = add_prefix_suffix(original_stem)
    output_path = output_folder / f"{new_stem}.png"

    # Avoid accidental overwrite if two renamed files collide
    if output_path.exists():
        unique = short_hash(str(relative_path))
        output_path = output_folder / f"{new_stem}_{unique}.png"

    return output_path


def downscale_image(input_path: Path, output_path: Path):
    with Image.open(input_path) as img:
        img.load()

        # Preserve transparency safely
        img = img.convert("RGBA")

        new_width = int(round(img.width * SCALE_FACTOR))
        new_height = int(round(img.height * SCALE_FACTOR))

        resized = img.resize((new_width, new_height), RESAMPLE_MODE)
        resized.save(output_path, format="PNG")


def main():
    png_files = []

    for path in BASE_FOLDER.rglob("*.png"):
        # Do not process the output folder if the script is run again
        if OUTPUT_ROOT in path.parents:
            continue

        png_files.append(path)

    png_files = sorted(png_files)
    total = len(png_files)

    print(f"Base folder: {BASE_FOLDER}")
    print(f"Output folder: {OUTPUT_ROOT}")
    print(f"Scale factor: {SCALE_FACTOR}")
    print(f"Found {total} PNG files.\n")

    failed = []

    for i, input_path in enumerate(png_files, start=1):
        relative_input = input_path.relative_to(BASE_FOLDER)
        output_path = make_output_path(input_path)

        try:
            downscale_image(input_path, output_path)
            print(f"{i} / {total}  →  {relative_input}")
        except Exception as e:
            failed.append((relative_input, str(e)))
            print(f"{i} / {total}  →  FAILED: {relative_input}")
            print(f"    Reason: {e}")

    print("\nDone.")

    if failed:
        print(f"\nFailed files: {len(failed)}")
        for file_path, reason in failed:
            print(f"- {file_path} | {reason}")
    else:
        print("No failures.")


if __name__ == "__main__":
    main()
