"""Parametric Toilet Cistern Shutoff Valve Knob & Stem-Socket Fit-Test Rings.

Designed for Bambu Lab A1 Mini (0.4 mm nozzle, Bambu Lab PLA Tough+ / eSUN PETG HS).
Print orientation (all parts): Front face down on build plate (Z = 0), zero supports.
"""

from __future__ import annotations

import math
from build123d import *

# =============================================================================
# Named Parameters (all dimensions in mm)
# =============================================================================

# --- Valve Stem & Screw Mating Interfaces ---
STEM_SQUARE_NOMINAL = 5.00       # Measured 5.0 x 5.0 mm square brass tip (4.0 mm long)
SOCKET_FLAT = 4.92               # Scientifically verified 24 mm 1-notch full-slice winner (40% Gyroid, By-object)
SOCKET_FLAT_DEPTH = 3.40         # Full flat-wall square engagement before lead-in chamfer
SOCKET_CHAMFER = 0.40            # 45° square lead-in chamfer (knob z=11.6..12.0; ring z=4.2..4.6)
DOGBONE_DIA = 0.80               # Corner-relief diameter at all 4 square corners
DOGBONE_INSET = 0.12             # Inset from flat wall so reliefs intersect at ~74° (no tangent slivers)

SHAFT_BORE_DIA = 8.40            # Clears Ø7.7 mm round brass shaft (+0.35 mm/side), starts 0.2 mm ahead of shoulder
SCREW_CLEARANCE_DIA = 4.50       # M4 retaining screw (3.8 mm thread OD) clearance hole
FRONT_CBORE_DIA = 8.60           # Front recess for Ø7.5 mm M4 pan head
FRONT_CBORE_DEPTH = 4.20         # Measured 4.2 mm screw-head recess depth
BRIDGE_LAYER_H = 0.20            # 2-stage sequential straight bridge over counterbore (zero supports)
SHELF_THICKNESS = 4.00           # Clamping web under screw head (z=4.2..8.2 -> 5.3 mm thread engagement)

# --- Full Replacement Knob Outer Envelope ---
KNOB_TOTAL_H = 23.80             # Measured 23.8 mm total height
SKIRT_EXT_H = 10.00              # Measured 10.0 mm smooth rear shroud height
GRIP_H = KNOB_TOTAL_H - SKIRT_EXT_H  # 13.8 mm fluted grip height
GRIP_BEVEL_H = 0.80              # 45° transition from fluted grip into smooth skirt (z=13.0..13.8)

GRIP_MAX_OD = 24.00              # Measured 24.0 mm max OD across 12 flutes
GRIP_FLUTE_COUNT = 12
GRIP_SCALLOP_R = 2.20
GRIP_SCALLOP_CENTER_R = 13.45    # Flute valley radius = 11.25 mm (Ø22.50 mm)
GRIP_LOBE_FILLET_R = 0.80

SKIRT_OD = 22.40                 # Smooth rear shroud OD (clears white supply-hose nut)
SKIRT_ID = 19.20                 # 1.6 mm wall (4 perimeters), +0.6 mm/side over Ø18.0 mm valve collar
Z_FLARE_START = 13.20            # Start of 45° internal self-supporting flare from Ø8.4 bore to Ø19.2 skirt

BOTTOM_CHAMFER = 0.40            # First-layer elephant's-foot chamfer
RIM_CHAMFER = 0.30               # Top/bore entry deburr & lead-in chamfer

# --- 6.0 mm Stem-Socket Fit-Test Ring / Full-Diameter Slice Set ---
RING_OD = 24.00                  # Exact 24.0 mm full-knob outer cross-section to match annular shrinkage 1:1
RING_FLUTE_COUNT = 12
RING_SCALLOP_R = 2.20
RING_SCALLOP_CENTER_R = 13.45
RING_LOBE_FILLET_R = 0.80
RING_HEIGHT = 6.00
RING_SHELF_Z = 0.80              # Front stop shelf (z=0.0..0.8) so socket prints mid-Z identical to full knob
NOTCH_R = 0.90
NOTCH_OUTSET = 0.25              # Radial outset past RING_OD/2 for crisp rim marker notches
RING_PLATE_SPACING_X = 100.00    # Symmetrical (±50, ±50) grid: 100 mm spacing (> 97 mm By-Object clearance) & centered on plate

# (name, across_flats_mm, notch_count, (plate_x_mm, plate_y_mm))
# Centered, symmetrical 100x100 mm square layout matching Plate 2 Sequence #1..#4:
RING_TOLERANCES: list[tuple[str, float, int, tuple[float, float]]] = [
    ("test_slice_488", 4.88, 1, (-50.0, -50.0)),
    ("test_slice_492", 4.92, 2, (-50.0,  50.0)),
    ("test_slice_496", 4.96, 3, ( 50.0, -50.0)),
    ("test_slice_500", 5.00, 4, ( 50.0,  50.0)),
]


# =============================================================================
# Geometry Builders
# =============================================================================

def make_fluted_sketch(
    outer_dia: float,
    flute_count: int,
    scallop_r: float,
    scallop_center_r: float,
    lobe_fillet_r: float,
) -> Sketch:
    """Create a C1-smooth analytic 12-flute 2D grip profile with exact outer_dia peak span."""
    half_pitch_deg = 180.0 / flute_count
    with BuildSketch() as sk:
        Circle(outer_dia / 2.0)
        with PolarLocations(radius=scallop_center_r, count=flute_count, start_angle=half_pitch_deg):
            Circle(scallop_r, mode=Mode.SUBTRACT)
        fillet(sk.vertices(), radius=lobe_fillet_r)
    return sk.sketch


def make_notch_cutter(notch_r: float = NOTCH_R, z_cyl_start: float = 4.6, z_top: float = 6.5) -> Part:
    """Create a 45°-bottomed revolved notch cutter that prints with zero overhang."""
    z_tip = z_cyl_start - notch_r
    with BuildPart() as nc:
        with BuildSketch(Plane.XZ):
            Polygon(
                (0.0, z_tip),
                (notch_r, z_cyl_start),
                (notch_r, z_top),
                (0.0, z_top),
                align=None,
            )
        revolve(axis=Axis.Z)
    return nc.part


def make_test_ring(socket_flat: float, notch_count: int) -> Part:
    """Build a 6.0 mm tall fluted stem-socket test ring with 1, 2, or 3 outer rim notches."""
    z_sock_start = RING_SHELF_Z                           # 0.8 mm
    z_sock_end = z_sock_start + SOCKET_FLAT_DEPTH         # 4.2 mm
    z_chamf_end = z_sock_end + SOCKET_CHAMFER             # 4.6 mm (clears Ø7.7 shoulder at z=4.8 by 0.2 mm)
    z_chamf_ov = z_chamf_end + 0.02
    chamf_grow = 2.0 * (SOCKET_CHAMFER + 0.02)
    half_w = socket_flat / 2.0
    dogbone_r = DOGBONE_DIA / 2.0
    dogbone_c = half_w - DOGBONE_INSET

    notch_tool = make_notch_cutter(NOTCH_R, z_cyl_start=z_chamf_end, z_top=RING_HEIGHT + 0.5)
    notch_radial_pos = (RING_OD / 2.0) + NOTCH_OUTSET

    with BuildPart() as bp:
        # 1. Base 12-flute body
        with BuildSketch(Plane.XY):
            add(
                make_fluted_sketch(
                    RING_OD,
                    RING_FLUTE_COUNT,
                    RING_SCALLOP_R,
                    RING_SCALLOP_CENTER_R,
                    RING_LOBE_FILLET_R,
                )
            )
        extrude(amount=RING_HEIGHT)

        # 2. Front Ø4.5 mm inspection / M4 screw clearance through-hole
        with Locations((0, 0, -0.5)):
            Cylinder(
                radius=SCREW_CLEARANCE_DIA / 2.0,
                height=RING_HEIGHT + 1.0,
                align=(Align.CENTER, Align.CENTER, Align.MIN),
                mode=Mode.SUBTRACT,
            )

        # 3. Square drive socket + 4x Ø0.8 mm corner-relief dogbones (z = 0.8 .. 4.65 mm)
        with BuildSketch(Plane.XY.offset(z_sock_start)):
            Rectangle(socket_flat, socket_flat)
            with Locations(
                ( dogbone_c,  dogbone_c),
                (-dogbone_c,  dogbone_c),
                (-dogbone_c, -dogbone_c),
                ( dogbone_c, -dogbone_c),
            ):
                Circle(dogbone_r)
        extrude(amount=(z_chamf_end + 0.05) - z_sock_start, mode=Mode.SUBTRACT)

        # 4. 0.4 mm × 45° square lead-in chamfer (z = 4.2 .. 4.62 mm)
        with BuildPart(mode=Mode.SUBTRACT):
            with BuildSketch(Plane.XY.offset(z_sock_end)):
                RectangleRounded(socket_flat, socket_flat, radius=0.2)
            with BuildSketch(Plane.XY.offset(z_chamf_ov)):
                RectangleRounded(socket_flat + chamf_grow, socket_flat + chamf_grow, radius=0.6)
            loft(ruled=True)

        # 5. Ø8.4 mm round-shaft clearance bore starting at z = 4.6 mm
        with Locations((0, 0, z_chamf_end)):
            Cylinder(
                radius=SHAFT_BORE_DIA / 2.0,
                height=(RING_HEIGHT - z_chamf_end) + 0.5,
                align=(Align.CENTER, Align.CENTER, Align.MIN),
                mode=Mode.SUBTRACT,
            )

        # 6. Support-free outer lobe notches (1..12 adjacent lobe markers spaced 30° apart)
        pitch_deg = 360.0 / RING_FLUTE_COUNT
        for i in range(notch_count):
            rad = math.radians(i * pitch_deg)
            nx = notch_radial_pos * math.cos(rad)
            ny = notch_radial_pos * math.sin(rad)
            add(notch_tool.moved(Location((nx, ny, 0.0))), mode=Mode.SUBTRACT)

        # 7. Finishing chamfers LAST
        bottom_face = bp.faces().sort_by(Axis.Z)[0]
        chamfer(bottom_face.outer_wire().edges(), length=BOTTOM_CHAMFER)
        chamfer(bottom_face.inner_wires()[0].edges(), length=RIM_CHAMFER)

        top_face = bp.faces().sort_by(Axis.Z)[-1]
        chamfer(top_face.inner_wires()[0].edges(), length=RIM_CHAMFER)

    return bp.part


def make_full_knob(socket_flat: float = SOCKET_FLAT) -> Part:
    """Build the solid-core high-torque toilet shutoff valve replacement knob."""
    z_socket_start = FRONT_CBORE_DEPTH + SHELF_THICKNESS   # 8.2 mm
    z_chamfer_start = z_socket_start + SOCKET_FLAT_DEPTH   # 11.6 mm
    z_shaft_bore_start = z_chamfer_start + SOCKET_CHAMFER  # 12.0 mm (0.2 mm ahead of Ø7.7 shoulder at z=12.2)

    half_w = socket_flat / 2.0
    dogbone_r = DOGBONE_DIA / 2.0
    dogbone_c = half_w - DOGBONE_INSET
    z_chamf_ov = z_shaft_bore_start + 0.02
    chamf_grow = 2.0 * (SOCKET_CHAMFER + 0.02)

    r_shaft = SHAFT_BORE_DIA / 2.0                         # 4.2 mm
    r_skirt_id = SKIRT_ID / 2.0                            # 9.6 mm
    r_skirt_od = SKIRT_OD / 2.0                            # 11.2 mm
    r_grip_od = GRIP_MAX_OD / 2.0                          # 12.0 mm
    z_skirt_pocket_start = Z_FLARE_START + (r_skirt_id - r_shaft)  # 18.6 mm (exact 45° internal flare)

    bridge_w = SCREW_CLEARANCE_DIA + 0.08
    bridge_span = 2.0 * math.sqrt((FRONT_CBORE_DIA / 2.0) ** 2 - (bridge_w / 2.0) ** 2) - 0.16

    with BuildPart() as bp:
        # 1. Solid 12-flute front grip body (z = 0.0 .. 13.8 mm)
        with BuildSketch(Plane.XY):
            add(
                make_fluted_sketch(
                    GRIP_MAX_OD,
                    GRIP_FLUTE_COUNT,
                    GRIP_SCALLOP_R,
                    GRIP_SCALLOP_CENTER_R,
                    GRIP_LOBE_FILLET_R,
                )
            )
        extrude(amount=GRIP_H)

        # 2. Rear smooth skirt body buried 0.8 mm into grip (z = 13.0 .. 23.8 mm)
        with Locations((0, 0, GRIP_H - GRIP_BEVEL_H)):
            Cylinder(
                radius=r_skirt_od,
                height=SKIRT_EXT_H + GRIP_BEVEL_H,
                align=(Align.CENTER, Align.CENTER, Align.MIN),
            )

        # 3. 45° external lathe taper trimming top of flutes smoothly into Ø22.4 skirt
        with BuildPart(mode=Mode.SUBTRACT):
            with BuildSketch(Plane.XZ):
                Polygon(
                    (r_grip_od + 0.05, GRIP_H - GRIP_BEVEL_H - 0.05),
                    (r_grip_od + 1.50, GRIP_H - GRIP_BEVEL_H - 0.05),
                    (r_grip_od + 1.50, GRIP_H + 0.05),
                    (r_skirt_od,       GRIP_H + 0.05),
                    (r_skirt_od,       GRIP_H),
                    align=None,
                )
            revolve(axis=Axis.Z)

        # 4. Continuous Ø4.5 mm M4 screw clearance hole through clamping shelf
        with Locations((0, 0, -0.5)):
            Cylinder(
                radius=SCREW_CLEARANCE_DIA / 2.0,
                height=z_socket_start + 0.8,
                align=(Align.CENTER, Align.CENTER, Align.MIN),
                mode=Mode.SUBTRACT,
            )

        # 5. Front Ø8.6 mm screw-head counterbore (z = 0.0 .. 4.2 mm)
        with Locations((0, 0, -0.5)):
            Cylinder(
                radius=FRONT_CBORE_DIA / 2.0,
                height=FRONT_CBORE_DEPTH + 0.5,
                align=(Align.CENTER, Align.CENTER, Align.MIN),
                mode=Mode.SUBTRACT,
            )

        # 6. Support-free 2-layer stepped straight bridge over counterbore (z = 4.2 .. 4.6 mm)
        with BuildSketch(Plane.XY.offset(FRONT_CBORE_DEPTH - 0.2)):
            Rectangle(bridge_span, bridge_w)
        extrude(amount=BRIDGE_LAYER_H + 0.2, mode=Mode.SUBTRACT)

        with BuildSketch(Plane.XY.offset(FRONT_CBORE_DEPTH + BRIDGE_LAYER_H - 0.2)):
            Rectangle(bridge_w, bridge_w)
        extrude(amount=BRIDGE_LAYER_H + 0.2, mode=Mode.SUBTRACT)

        # 7. Square stem socket + 4x Ø0.8 mm corner-relief dogbones (z = 8.20 .. 12.05 mm)
        with BuildSketch(Plane.XY.offset(z_socket_start)):
            Rectangle(socket_flat, socket_flat)
            with Locations(
                ( dogbone_c,  dogbone_c),
                (-dogbone_c,  dogbone_c),
                (-dogbone_c, -dogbone_c),
                ( dogbone_c, -dogbone_c),
            ):
                Circle(dogbone_r)
        extrude(amount=(z_shaft_bore_start + 0.05) - z_socket_start, mode=Mode.SUBTRACT)

        # 8. 0.4 mm × 45° square lead-in chamfer (z = 11.60 .. 12.02 mm)
        with BuildPart(mode=Mode.SUBTRACT):
            with BuildSketch(Plane.XY.offset(z_chamfer_start)):
                RectangleRounded(socket_flat, socket_flat, radius=0.2)
            with BuildSketch(Plane.XY.offset(z_chamf_ov)):
                RectangleRounded(socket_flat + chamf_grow, socket_flat + chamf_grow, radius=0.6)
            loft(ruled=True)

        # 9. Unified coaxial rear bore: Ø8.4 shaft bore (z=12.0..13.2) -> 45° flare (z=13.2..18.6) -> Ø19.2 skirt (z=18.6..23.8)
        with BuildPart(mode=Mode.SUBTRACT):
            with BuildSketch(Plane.XZ):
                Polygon(
                    (0.0,        z_shaft_bore_start),
                    (r_shaft,    z_shaft_bore_start),
                    (r_shaft,    Z_FLARE_START),
                    (r_skirt_id, z_skirt_pocket_start),
                    (r_skirt_id, KNOB_TOTAL_H + 0.5),
                    (0.0,        KNOB_TOTAL_H + 0.5),
                    align=None,
                )
            revolve(axis=Axis.Z)

        # 10. Finishing chamfers LAST
        bottom_face = bp.faces().sort_by(Axis.Z)[0]
        chamfer(bottom_face.outer_wire().edges(), length=BOTTOM_CHAMFER)
        chamfer(bottom_face.inner_wires()[0].edges(), length=BOTTOM_CHAMFER)

        top_face = bp.faces().sort_by(Axis.Z)[-1]
        chamfer(top_face.outer_wire().edges(), length=RIM_CHAMFER)
        chamfer(top_face.inner_wires()[0].edges(), length=RIM_CHAMFER)

    return bp.part


# =============================================================================
# Build Parts & Optional ocp_viewer Live Preview
# =============================================================================

toilet_valve_knob = make_full_knob(SOCKET_FLAT)
knob_variants = {
    f"knob_{int(round(flat_mm * 100))}": make_full_knob(flat_mm)
    for _, flat_mm, _, _ in RING_TOLERANCES
}
test_rings = {
    name: make_test_ring(flat_mm, n_notches).moved(Location((xy_pos[0], xy_pos[1], 0.0)))
    for name, flat_mm, n_notches, xy_pos in RING_TOLERANCES
}
test_rings_plate = Compound(list(test_rings.values()))
result = toilet_valve_knob

if __name__ == "__main__":
    print(f"toilet_valve_knob bbox: {toilet_valve_knob.bounding_box().size}, volume: {toilet_valve_knob.volume:.1f} mm³")
    for name, ring in test_rings.items():
        print(f"{name} bbox: {ring.bounding_box().size}, volume: {ring.volume:.1f} mm³")

    try:
        from ocp_viewer import Camera, show as ocp_show

        preview_rings = [
            ring.moved(Location((0.0, -30.0, 0.0))) for ring in test_rings.values()
        ]
        ocp_show(
            toilet_valve_knob,
            *preview_rings,
            names=["toilet_valve_knob", *test_rings.keys()],
            reset_camera=Camera.RESET,
            port=3939,
        )
    except Exception as exc:
        print(f"ocp_viewer preview skipped (headless or viewer not running): {exc}")
