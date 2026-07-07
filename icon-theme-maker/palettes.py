"""Theme palettes for the Flat Material icon theme maker.

One set = 10 themes. Palette families follow the flat-design rules from the
ui-ux-pro-max style database (solid high-saturation colors, no gradients,
no shadows, limited palette) and echo theme families already present in
this repository (Catppuccin, Nord, Gruvbox, ...).

Each palette needs only 4 anchor colors; shades are derived in icons.py:
  primary - folder / container color
  accent  - highlights, folds, glyph pops
  paper   - document / light-surface color
  ink     - dark-surface / outline color
"""

SET_1 = [
    {"name": "Flat Material Blue",    "primary": "#2196F3", "accent": "#FFC107", "paper": "#FAFAFA", "ink": "#263238"},
    {"name": "Flat Material Nord",    "primary": "#81A1C1", "accent": "#88C0D0", "paper": "#ECEFF4", "ink": "#2E3440"},
    {"name": "Flat Material Dracula", "primary": "#BD93F9", "accent": "#FF79C6", "paper": "#F8F8F2", "ink": "#282A36"},
    {"name": "Flat Material Gruvbox", "primary": "#D79921", "accent": "#FB4934", "paper": "#FBF1C7", "ink": "#282828"},
    {"name": "Flat Material Mocha",   "primary": "#89B4FA", "accent": "#F5C2E7", "paper": "#CDD6F4", "ink": "#1E1E2E"},
    {"name": "Flat Material Emerald", "primary": "#10B981", "accent": "#F59E0B", "paper": "#F0FDF4", "ink": "#064E3B"},
    {"name": "Flat Material Sunset",  "primary": "#FF7043", "accent": "#26C6DA", "paper": "#FFF3E0", "ink": "#3E2723"},
    {"name": "Flat Material Rose",    "primary": "#EC4899", "accent": "#8B5CF6", "paper": "#FDF2F8", "ink": "#500724"},
    {"name": "Flat Material Slate",   "primary": "#64748B", "accent": "#38BDF8", "paper": "#F1F5F9", "ink": "#0F172A"},
    {"name": "Flat Material Solar",   "primary": "#268BD2", "accent": "#CB4B16", "paper": "#FDF6E3", "ink": "#073642"},
]

SETS = {1: SET_1}
