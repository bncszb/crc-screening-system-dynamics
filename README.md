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

Run the generated PySD model:

```python
from pathlib import Path
import crc_screening
import pysd

model_path = Path(crc_screening.__file__).with_name("model.py")
model = pysd.load(model_path)
print(model.run(return_columns=["A", "B", "C"]))
```

The editable Vensim source is [model.mdl](src/crc_screening/model.mdl);
[model.py](src/crc_screening/model.py) is generated from it by PySD. After
editing the source, regenerate the Python model with:

```sh
uv run python -c 'import pysd; pysd.read_vensim("src/crc_screening/model.mdl")'
```

Run the focused checks with `uv run python -m unittest discover -s tests`.

## TODO

- [ ] Create a skill for transforming draw.io diagrams into PySD models.
  The planned workflow is to integrate online draw.io with Git, pull diagram
  changes locally, and use Claude with the skill to transform them.
- [ ] Add a draw.io plugin or MCP integration for Claude.