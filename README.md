# Illustrative PySD feedback model

The [diagram](docs/model.drawio) describes a balancing loop: A increases B,
B decreases C, and C increases A. Its equations and values are illustrative,
not a validated colorectal cancer screening model.
[Open it in diagrams.net](https://app.diagrams.net/#Hbncszb%2Fcrc-screening-system-dynamics%2Fmain%2Fdocs%2Fmodel.drawio)
to view or edit it from GitHub.

A, B, and C are dimensionless stocks. In years, the assumed dynamics are
`dA/dt = (C - A) / tau A`, `dB/dt = (A - B) / tau B`, and
`dC/dt = (1 / (1 + B) - C) / tau C`. All adjustment times are one
year; initial values are A = 0, B = 0, C = 1. PySD uses Euler integration
from year 0 to 20 with a 0.125-year step.

The figure below is drawn from [model.mdl](models/model.mdl) by `just figure`,
in the diagram's layout, so the two can be compared directly. Signs are
computed from the equations; anything that disagrees with the diagram is red
(`0` means the link has no effect with the current values).

![Model structure computed from model.mdl](docs/model-from-mdl.svg)

Run the generated PySD model:

```python
from pathlib import Path
import crc_screening
import pysd

model_path = Path(crc_screening.__file__).parent / "gen" / "model.py"
model = pysd.load(model_path)
print(model.run(return_columns=["A", "B", "C"]))
```

The editable Vensim source is [model.mdl](models/model.mdl);
[model.py](src/crc_screening/gen/model.py) is generated from it by PySD. After
editing the source, regenerate the Python model with `just translate`.

Run the focused checks with `uv run python -m unittest discover -s tests` and
`just check`.

## From diagram to model

Run `just diagram-to-mdl` to start Claude Code with the
[drawio-to-mdl skill](.claude/skills/drawio-to-mdl/SKILL.md). It reads
`docs/model.drawio` (node labels, edge labels and free text boxes), asks about
missing or conflicting information, and updates `models/model.mdl`. Then run
`just translate` to regenerate the PySD model.

## TODO

- [x] Create a skill for transforming draw.io diagrams into PySD models.
  The planned workflow is to integrate online draw.io with Git, pull diagram
  changes locally, and use Claude with the skill to transform them.
- [ ] Add a draw.io plugin or MCP integration for Claude.