---
title: Big Sister Puzzle
category: Gifts
status: Working
material: Basswood 3 mm
operation: Engrave + Cut
tags: [puzzle, gift, announcement, big-sister, kids]
summary: 24-piece jigsaw puzzle that reveals "You're going to be a big Sister!" with flowers and hearts, 193 × 290 mm.
---

# Big Sister Puzzle

![Layout](images/layout.png)

*Layout rendered from the LightBurn file (a photo of the finished puzzle is still to come). Red: puzzle cut lines. Black: text fill. Blue: flower and heart outlines.*

A pregnancy announcement for an older sibling: a jigsaw puzzle that spells out *"You're going to be a big Sister!"* once it's put together. The text is in Lucida Handwriting, with outlined flowers and hearts down the right side and along the bottom.

## Files

| File | Description |
|------|-------------|
| [`files/BigSisterPuzzle.lbrn2`](files/BigSisterPuzzle.lbrn2) | LightBurn project (LightBurn 2.1.02) with all three layers and their settings |

The text is saved as editable text, so you can change the wording in LightBurn, for example "big Brother!". LightBurn needs the **Lucida Handwriting** font installed to edit it. Without that font, LightBurn still opens the file using the saved outline of the text, but the wording can't be changed.

## Size

| Item | Value |
|------|-------|
| Puzzle size | 193.1 × 289.6 mm (7.6 × 11.4 in) |
| Pieces | 24 (4 across × 6 down) |
| Text area | About 131 × 210 mm |
| Position in file | Starts 10 mm from the origin on both X and Y |

## Material

| Item | Value |
|------|-------|
| Material | Basswood |
| Size / thickness | 3 mm thick, sheet at least 194 × 290 mm |
| Supplier | Not recorded |
| Prep | Not recorded |

## Laser Settings

Machine (LightBurn device name): **Devil1 Lite**. Speeds are in mm/s.

| Layer | Operation | Power (%) | Speed (mm/s) | Passes | Order | Notes |
|-------|-----------|-----------|--------------|--------|-------|-------|
| C02 | Fill (text) | 80 | 80 | 1 | 1st | Air assist off for this layer |
| C03 | Line (flowers and hearts) | 80 | 85 | 1 | 2nd | |
| C00 | Line (cut the puzzle pieces) | 100 | 2.5 | 2 | 3rd | Cuts last so the sheet doesn't shift during engraving |

The file is set to run its layers in this order, and to cut inner shapes before outer ones. The fill's line interval and the focus and air settings for the other layers weren't changed from LightBurn's defaults, so the file doesn't record them.

## Process / Finishing

1. Secure the sheet flat, frame the job, and run all three layers in one job. The engraving runs first and the cut runs last.
2. Check that the cut went all the way through before you move the sheet. If it didn't, run the C00 layer again on its own.
3. Sand the pieces with 220-grit to remove scorch marks and fuzz from the cut edges.
4. Paint.

## License

Repository default: project files and docs are [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) (credit required, no commercial use, remixes keep the license). See the repository [`LICENSE`](../../LICENSE).

## Notes & Revision History

- **v1.0** (2026-11-20): first version added to the repo. Cut in 3 mm basswood with these settings, then sanded (220) and painted. Photo still to come.
