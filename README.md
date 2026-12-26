# 3D Prints

Parametric, 3D-printable designs and repair parts built in Python with [`build123d`](https://github.com/gumyr/build123d), tuned for FDM printing on a **Bambu Lab A1 Mini** (0.4 mm nozzle, zero-support geometry).

## Models

| Model | Description | Source | Exports |
| --- | --- | --- | --- |
| [Toilet Valve Knob](models/toilet-valve-knob/) | Solid-core replacement knob for a 5.0 × 5.0 mm square-stem toilet cistern shutoff valve, plus a 4-tolerance fit-test slice set | [`model.py`](models/toilet-valve-knob/model.py) | [STEP / STL](models/toilet-valve-knob/exports/) |

## Regenerating Models Locally

Each model folder contains a standalone parametric `model.py` script alongside pre-exported `.step` and `.stl` files.

Using [`uv`](https://docs.astral.sh/uv/):

```bash
uv venv
source .venv/bin/activate
uv pip install -r requirements.txt

# Run a model script (prints bounding boxes & volumes; opens ocp_viewer if running)
python models/toilet-valve-knob/model.py
```

Or with standard `pip`:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python models/toilet-valve-knob/model.py
```

To customize dimensions, edit the named parameters at the top of the model's `model.py` and re-export `.step` / `.stl` using `build123d`'s `export_step` / `export_stl`.

## License

Unless noted otherwise, all CAD scripts, models, and renders in this repository are licensed under the **Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)** license. See [LICENSE](LICENSE) for details.
