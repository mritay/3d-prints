# Toilet Cistern Shutoff Valve Knob (Parametric)

A high-torque, zero-support replacement knob for a toilet cistern shutoff valve with a **5.0 × 5.0 mm square brass stem** and **M4 retaining screw**. Includes a **4-tolerance full-diameter fit-test slice set** (1–4 outer rim notches) so you can dial in the exact press/snug fit on your printer and filament before printing the full knob.

- **MakerWorld:** _[Link coming soon — paste MakerWorld URL here]_
- **CAD Source:** [`model.py`](model.py)
- **Ready-to-Slice Exports:** [`exports/`](exports/) (`.step` recommended for Bambu Studio, plus `.stl`)

## Previews

| Isometric View | Cross-Section (XZ) |
| :---: | :---: |
| ![Isometric view of the toilet valve knob](renders/knob_iso.png) | ![XZ cross-section showing solid core, stepped bridge, and 45-degree internal flare](renders/knob_section_xz.png) |

## Key Tunable Parameters (`model.py`)

All dimensions are defined in millimeters at the top of [`model.py`](model.py):

| Parameter | Default | Description |
| --- | --- | --- |
| `STEM_SQUARE_NOMINAL` | `5.00 mm` | Nominal measured square brass stem tip width |
| `SOCKET_FLAT` | `4.92 mm` | Default socket across-flats width (verified winner for PLA Tough+ on A1 Mini) |
| `SOCKET_FLAT_DEPTH` | `3.40 mm` | Full flat-wall square engagement depth before lead-in chamfer |
| `SOCKET_CHAMFER` | `0.40 mm` | 45° square lead-in chamfer at socket entry |
| `DOGBONE_DIA` / `DOGBONE_INSET` | `0.80 mm` / `0.12 mm` | Corner-relief dogbones at all 4 square corners so torque bears on flat faces |
| `SHAFT_BORE_DIA` | `8.40 mm` | Clearance bore for the Ø7.7 mm round brass shaft behind the square tip |
| `SCREW_CLEARANCE_DIA` | `4.50 mm` | M4 retaining screw clearance hole |
| `FRONT_CBORE_DIA` / `FRONT_CBORE_DEPTH` | `8.60 mm` / `4.20 mm` | Front counterbore recess for the M4 pan-head screw (uses a 2-layer stepped straight bridge for zero supports) |
| `GRIP_MAX_OD` | `24.00 mm` | Outer diameter across the 12 fluted grip lobes |
| `KNOB_TOTAL_H` / `SKIRT_EXT_H` | `23.80 mm` / `10.00 mm` | Total knob height and smooth rear shroud height |
| `SKIRT_OD` / `SKIRT_ID` | `22.40 mm` / `19.20 mm` | Rear shroud outer/inner diameters (1.6 mm wall, clears Ø18.0 mm valve collar) |
| `RING_TOLERANCES` | `4.88, 4.92, 4.96, 5.00 mm` | 4-slice fit-test plate tolerances (marked with 1, 2, 3, and 4 rim notches) |

## Recommended Bambu Studio Settings

- **Orientation:** Front face down on the build plate (`Z = 0`), **zero supports**
- **Material:** **Bambu Lab PLA Tough+** (or **eSUN PETG HS** for humid/wet environments)
- **Nozzle:** `0.4 mm`
- **Layer Height:** `0.16 mm`
- **Wall Loops:** `6`
- **Top / Bottom Shell Layers:** `5`
- **Infill:** `35–40%` **Gyroid** (avoid 100% infill so over-extrusion does not shrink the calibrated square socket)
- **Seam Position:** `Aligned` (tucks cleanly into a corner relief)

## Fit-Test Workflow

1. Print `exports/fit-test-slices-24mm-plate.step` (4 full-diameter 6 mm slices with 1–4 rim notches corresponding to `4.88`, `4.92`, `4.96`, and `5.00 mm` across flats).
2. Test-fit each slice on your valve's 5.0 mm square brass stem to find the firmest zero-play fit.
3. Print the matching full knob export (`toilet-valve-knob-4.88mm-matches-1notch.step` through `5.00mm-matches-4notch.step`), or tweak `SOCKET_FLAT` in `model.py` and re-export.
