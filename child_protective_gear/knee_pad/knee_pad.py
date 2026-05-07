"""Parametric children's adjustable cycling knee pad shell using build123d.

This script creates a smooth protective shell with side strap slots and front
ventilation openings. It also includes optional export code for STEP and STL.

Note: Export calls are provided but should be run locally where CAD dependencies
(build123d/OCP) are installed.
"""

from build123d import (
    BuildPart,
    BuildSketch,
    Circle,
    Ellipse,
    GridLocations,
    Mode,
    Plane,
    Pos,
    RectangleRounded,
    extrude,
    fillet,
    export_step,
    export_stl,
)

# -----------------------------------------------------------------------------
# Parametric dimensions (mm)
# -----------------------------------------------------------------------------
OVERALL_LENGTH = 120.0
OVERALL_WIDTH = 85.0
SHELL_THICKNESS = 3.0

# Base shell shaping
BASE_DOME_HEIGHT = 22.0       # dome rise from the back/base toward front peak
BASE_CORNER_RADIUS = 18.0     # keeps the shell outline fully rounded
TOP_BLEND_RADIUS = 5.0        # softens sharp edge transitions around outer rim

# Strap slot parameters (two horizontal slots per side)
STRAP_SLOT_LENGTH = 28.0
STRAP_SLOT_HEIGHT = 6.0
STRAP_SLOT_CORNER_RADIUS = 2.0
SLOT_EDGE_INSET = 11.0        # offset from side edge inward
SLOT_VERTICAL_SPACING = 18.0  # spacing between upper/lower slots on each side
SLOT_CENTER_Z = 8.0           # slot vertical center along shell wall area

# Ventilation pattern (honeycomb-like circular array)
VENT_HOLE_RADIUS = 3.0
VENT_X_SPACING = 12.0
VENT_Y_SPACING = 10.0
VENT_COLS = 4
VENT_ROWS = 3
VENT_CENTER_OFFSET_Y = 6.0

# Export paths (repo-relative when run from repository root)
STEP_PATH = "child_protective_gear/knee_pad/knee_pad.step"
STL_PATH = "child_protective_gear/knee_pad/knee_pad.stl"


# -----------------------------------------------------------------------------
# Modeling steps
# -----------------------------------------------------------------------------
# 1) Create a rounded 2D profile that defines the shell footprint.
# 2) Extrude it into a smooth, shallow dome for protection.
# 3) Fillet the top perimeter to remove any hard edge.
# 4) Cut two horizontal strap slots on each side for adjustable straps.
# 5) Cut a front-centered ventilation array for breathability.
with BuildPart() as knee_pad:
    # Step 1: Rounded shell footprint sketch (no sharp corners).
    with BuildSketch(Plane.XY):
        RectangleRounded(
            OVERALL_LENGTH,
            OVERALL_WIDTH,
            BASE_CORNER_RADIUS,
        )

    # Step 2: Form a curved dome by extruding the rounded footprint.
    # A positive taper helps create a protective shell-like crown.
    extrude(amount=BASE_DOME_HEIGHT, taper=-16)

    # Step 3: Blend outer top edges for safer contact surfaces.
    fillet(knee_pad.edges().group_by("Z")[-1], radius=TOP_BLEND_RADIUS)

    # Step 4: Add strap slots (2 on left + 2 on right), horizontal orientation.
    # Slots are placed on a vertical side workplane to pass straps through.
    side_plane = Plane.YZ.offset(OVERALL_LENGTH / 2 - SLOT_EDGE_INSET)
    with BuildSketch(side_plane):
        with GridLocations(0, SLOT_VERTICAL_SPACING, 1, 2):
            RectangleRounded(
                STRAP_SLOT_LENGTH,
                STRAP_SLOT_HEIGHT,
                STRAP_SLOT_CORNER_RADIUS,
                align=("CENTER", "CENTER"),
            )
    extrude(amount=OVERALL_WIDTH, mode=Mode.SUBTRACT, both=True)

    mirror_plane = Plane.YZ.offset(-(OVERALL_LENGTH / 2 - SLOT_EDGE_INSET))
    with BuildSketch(mirror_plane):
        with GridLocations(0, SLOT_VERTICAL_SPACING, 1, 2):
            RectangleRounded(
                STRAP_SLOT_LENGTH,
                STRAP_SLOT_HEIGHT,
                STRAP_SLOT_CORNER_RADIUS,
                align=("CENTER", "CENTER"),
            )
    extrude(amount=OVERALL_WIDTH, mode=Mode.SUBTRACT, both=True)

    # Step 5: Add front ventilation openings using a staggered circular layout
    # (honeycomb-like feel while remaining easy to parameterize).
    with BuildSketch(Plane.XY.offset(BASE_DOME_HEIGHT * 0.7)):
        for row in range(VENT_ROWS):
            row_shift = (VENT_X_SPACING / 2) if (row % 2) else 0
            y = (row - (VENT_ROWS - 1) / 2) * VENT_Y_SPACING + VENT_CENTER_OFFSET_Y
            for col in range(VENT_COLS):
                x = (col - (VENT_COLS - 1) / 2) * VENT_X_SPACING + row_shift
                Pos(x, y) * Circle(VENT_HOLE_RADIUS)
    extrude(amount=SHELL_THICKNESS * 2, mode=Mode.SUBTRACT, both=True)


# -----------------------------------------------------------------------------
# Optional exports (do not execute in restricted/cloud environments)
# -----------------------------------------------------------------------------
if __name__ == "__main__":
    # Export the modeled part as STEP and STL for CAD/manufacturing workflows.
    export_step(knee_pad.part, STEP_PATH)
    export_stl(knee_pad.part, STL_PATH)
    print(f"Exported: {STEP_PATH}")
    print(f"Exported: {STL_PATH}")
