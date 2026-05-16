# PVGames44DownScaler
- Downscaler for PVGames to 0.6875x 64px -> 44px base asset ratios. 

A Python script for recursively downscaling purchased PVGames 2.5D PNG assets from a 64 px base ratio to a 44 px base ratio using nearest-neighbor scaling.

This repository is intended as an experimental workflow helper for adapting PVGames assets toward compatibility with Ultima Online-style tools and engines such as:

- ClassicUO
- UO Fiddler
- CentrED#
- ServUO
- ModernUO

The script recursively processes PNG files, preserves transparency, renames folders/files consistently, and outputs converted assets into a separate folder structure.

## Important Disclaimer

ONLY USE THIS WITH PVGAME ASSETS IF YOU HAVE BOUGHT THEM OFF ITCH.IO.

PVGames assets are commercial assets and are NOT included with this repository.

You must legally purchase the assets from PVGames before using this workflow.

## Experimental Status / No Guarantees

This repository should currently be viewed as:

- an experimental workflow example
- a starter conversion pipeline
- a proof-of-concept utility
- a workflow helper for experimentation

The original 88 px upscaler workflow has been tested more substantially.

This 44 px downscaler workflow has NOT been extensively tested yet.

The mathematical resizing process itself should work correctly, but practical compatibility with:

- ClassicUO
- UO Fiddler
- CentrED#
- ServUO
- ModernUO

is NOT guaranteed.

Some assets may work immediately.

Some assets may require:

- manual cleanup
- offset correction
- sprite sheet restructuring
- slicing changes
- alignment fixes
- collision adjustment
- transparency cleanup
- palette adjustment
- import pipeline changes

Even if an asset becomes mathematically compatible in scale, practical compatibility can still vary significantly depending on:

- the asset type
- the target engine
- animation complexity
- tile alignment assumptions
- import workflow requirements

This repository intentionally keeps the workflow relatively simple and transparent.

There may be significantly better or more optimized approaches for preparing PVGames assets for Ultima Online-style engines.

This repository should not be considered a guaranteed production-ready conversion pipeline.

Use at your own discretion.

## Related Project

The original tested 88 px upscaler project can be found here:

:contentReference[oaicite:0]{index=0}

That project scales assets upward toward an 88 px base tile ratio.

This repository performs the reverse direction:

```text
64 px → 44 px
```

## What This Script Does

The script:

- recursively scans for PNG files
- preserves folder hierarchy
- renames folders and files consistently
- preserves PNG transparency
- uses nearest-neighbor scaling for sharper pixel-art-style resizing
- outputs converted assets into a separate output folder
- avoids overwriting collisions with deterministic hashes

## Scaling Ratio

This project uses:

```python
SCALE_FACTOR = 44 / 64
```

Which equals:

```text
0.6875
```

Examples:

| Original | Output |
|---|---|
| 64 px | 44 px |
| 128 px | 88 px |
| 256 px | 176 px |

## Expected Folder Cleanup

This script is intended for use after cleaning up the raw unzipped PVGames asset structure.

Recommended cleanup includes:

### 1. Cleaner Folder Names

Example:

```text
PVG_NaturePackVol1
```

becomes:

```text
Nature Pack Vol 1
```

### 2. Removing Redundant Nested Folders

Raw unzipped folders sometimes look like:

```text
Characters Vol 1/
    Characters Vol 1/
        actual_assets/
```

Recommended structure:

```text
Characters Vol 1/
    actual_assets/
```

### 3. Optional Documentation Cleanup

Extra files like:

- .docx
- readme files
- informational documents

can optionally be removed for cleanliness.

The script only processes PNG files.

### 4. Place The Script In The Root Folder

Place:

```text
down-scale-script.py
```

inside the cleaned root asset directory.

## Example Structure

Before:

```text
Assets/
    Nature Pack Vol 1/
    WW2 Characters/
    Dungeon/
    down-scale-script.py
```

After running:

```text
Assets/
    Nature Pack Vol 1/
    WW2 Characters/
    Dungeon/
    down-scale-script.py

    PVGames44/
        PVGames_Nature_Pack_Vol_1_44/
        PVGames_WW2_Characters_44/
        PVGames_Dungeon_44/
```

## Installation

Install Pillow:

```bash
pip install pillow
```

## Running The Script

From the root asset folder:

```bash
python down-scale-script.py
```

## Output Folder

The converted files are written into:

```text
PVGames44/
```

The original assets remain untouched.

## Notes About Practical Compatibility

This repository primarily focuses on:

- pixel ratio conversion
- base scale conversion
- recursive PNG processing
- workflow experimentation

This repository does NOT currently solve larger pipeline issues that may exist when adapting assets into Ultima Online ecosystems.

Examples of additional work that may still be required:

- sprite slicing
- animation rebuilding
- import metadata generation
- wall alignment
- object offsets
- shadow cleanup
- tile origin correction
- collision adjustments
- manual editing
- palette workflows

However, many assets may still work surprisingly well after conversion depending on the target engine and workflow.

## Optimization Possibilities

This script intentionally keeps the workflow relatively simple and transparent.

More advanced or optimized approaches could potentially include:

- automated offset generation
- sprite sheet analysis
- AI-assisted slicing
- metadata generation
- automatic UO tile alignment
- animation reconstruction
- palette conversion workflows
- batch import/export tooling for UO ecosystems

This repository does not currently attempt to solve those larger pipeline challenges.

## Why Nearest Neighbor?

The script uses:

```python
Image.NEAREST
```

for resizing.

This preserves sharper edges and tends to work better for pixel-art-style workflows compared to blurrier interpolation methods.

## License

This repository only contains the conversion script.

No PVGames assets are included.

Please respect the original PVGames asset license terms.

## Credits

- PVGames for the original assets
- Pillow (PIL) for image processing
- ClassicUO ecosystem developers
- ServUO ecosystem developers
- CentrED# developers
- ModernUO developers
