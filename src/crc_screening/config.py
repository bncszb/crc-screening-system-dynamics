"""Project paths and settings shared by the package, the tests and the tools."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

# Model files
DRAWIO = ROOT / "docs" / "model.drawio"
MDL = ROOT / "models" / "model.mdl"
GENERATED_MODEL = ROOT / "src" / "crc_screening" / "gen" / "model.py"

# Model figure (mdl-figure)
FIGURE_SVG = ROOT / "docs" / "model-from-mdl.svg"
POLARITY_SAMPLES = 5  # points of the baseline run where link polarity is measured
MATERIAL_STROKE = 3  # diagram arrows at least this thick are material flows (docs/rajzolasi-utmutato.md, section 3)
FIGURE_INK = "#333333"
FIGURE_MISMATCH = "#c0392b"
FIGURE_FILL = {"Stock": "#dae8fc", "Auxiliary": "#fff2cc", "Constant": "#eeeeee"}
