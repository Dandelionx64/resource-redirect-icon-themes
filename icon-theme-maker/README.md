# Flat Material Icon Theme Maker

Generates flat-material icon themes **in sets of 10**, then reruns over the
set to produce a **spec image** per theme plus a master contact sheet.

![contact sheet](specs/set-1%20contact%20sheet.png)

## Usage

```bash
pip install cairosvg pillow

python3 make_themes.py --set 1           # pass 1: build the 10 themes of set 1
python3 make_themes.py --set 1 --specs   # pass 2: rerun to render 10 spec images
python3 make_themes.py --set 1 --all     # both passes
```

## Output format (per theme)

Each theme is written to `output/<Theme Name>/` and packaged to
`themes/<Theme Name>.zip`:

```
Flat Material Blue/
├── svg/<icon>.svg          # 16 vector sources
├── png/<size>/<icon>.png   # rasters at 16 24 32 48 64 128 256
├── ico/<icon>.ico          # multi-resolution Windows .ico (all 7 sizes)
└── index.theme             # freedesktop icon-theme descriptor
```

Spec images land in `specs/`: one sheet per theme (palette swatches with hex
codes + the full icon grid on light and dark strips) and one contact sheet
for the whole set.

## Icon set (16 icons)

folder, folder-open, document, image, music, video, archive, code, terminal,
settings, trash, home, download, mail, browser, star

## Set 1 themes (10)

Blue, Nord, Dracula, Gruvbox, Mocha (Catppuccin), Emerald, Sunset, Rose,
Slate, Solar — palette families chosen to echo the theme families already in
this repository.

## Design language

Sourced from the `ui-ux-pro-max` style database ("Flat Design" entry):

- solid fills only — no gradients, no shadows
- depth via a darker shade of the same hue (two-tone), never elevation
- simple geometric shapes, small corner radii
- limited palette: 4 anchor colors per theme (primary, accent, paper, ink);
  all other shades are derived programmatically

## Adding a set

Add a list of 10 palettes to `palettes.py` (`SET_2 = [...]`, register in
`SETS`) — each palette is just `name` + 4 hex anchors. Rerun with `--set 2`.

## Dependencies

- Python 3 stdlib + [cairosvg](https://cairosvg.org/) (SVG rasterizer)
  + [Pillow](https://python-pillow.org/) (ICO packing, spec sheets)
