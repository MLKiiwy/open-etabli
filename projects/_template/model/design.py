"""Sample frame — the starting point for a new project and the pipeline's smoke test.

A small table: four legs, rails between them, a notched lower shelf and an overhanging top.
Change the numbers below and run `mise run build _template` to see everything follow.

Axes: X = width (left to right), Y = depth (front to back), Z = height. Millimetres.
"""

from woodkit import Board, Design, Dim, Hardware, Hole, Notch, Panel

# --- parameters --------------------------------------------------------------
WIDTH = 1200       # frame, outside of legs
DEPTH = 600
HEIGHT = 850       # floor to top surface
OVERHANG = 40      # top beyond the frame, all round (somewhere to put a clamp)
SHELF_Z = 150      # underside of the lower shelf

LEG = "vuren-44x94"    # 44 thick (along X), 94 wide (along Y)
RAIL = "vuren-44x94"
SHELF_RAIL = "vuren-44x69"
SHEET = "plywood-pine-18"
T, W94, W69, PLY = 44, 94, 69, 18   # sizes of the stock above, used for positions

leg_h = HEIGHT - PLY
rail_z = leg_h - W94                # rails sit flush with the top of the legs

# --- parts -------------------------------------------------------------------
# Legs: two clearance holes near the top for the screws into the long rail's end grain.
# The back legs are the same piece turned round (wide="-y"), so one cut-list line covers all four.
leg = Board("leg", LEG, leg_h, axis="z", wide="y",
            holes=[Hole(-25, 22, d=5), Hole(-69, 22, d=5)], step=1)

long_rail = Board("long rail", RAIL, WIDTH - 2 * T, axis="x", wide="z", step=1)
short_rail = Board("short rail", RAIL, DEPTH - 2 * W94, axis="y", wide="z", step=2)
shelf_rail = Board("shelf rail", SHELF_RAIL, WIDTH - 2 * T, axis="x", wide="z", step=3)

shelf = Panel("shelf", SHEET, (WIDTH, DEPTH), step=3,
              notches=[Notch(0, T, W94, "near"), Notch(-T, T, W94, "near"),
                       Notch(0, T, W94, "far"), Notch(-T, T, W94, "far")],
              note="corners notched round the legs")

top = Panel("top", SHEET, (WIDTH + 2 * OVERHANG, DEPTH + 2 * OVERHANG), step=4,
            holes=[Hole(x, y, d=4) for x in (200, 640, 1080)
                   for y in (OVERHANG + T / 2, DEPTH + OVERHANG - T / 2)],
            note="screwed down into the long rails")

parts = [
    leg.placed(0, 0, 0),
    leg.placed(WIDTH - T, 0, 0),
    leg.placed(0, DEPTH - W94, 0, wide="-y"),
    leg.placed(WIDTH - T, DEPTH - W94, 0, wide="-y"),
    long_rail.placed(T, 0, rail_z),
    long_rail.placed(T, DEPTH - T, rail_z),
    short_rail.placed(0, W94, rail_z),
    short_rail.placed(WIDTH - T, W94, rail_z),
    shelf_rail.placed(T, 0, SHELF_Z - W69),
    shelf_rail.placed(T, DEPTH - T, SHELF_Z - W69),
    shelf.placed(0, 0, SHELF_Z),
    top.placed(-OVERHANG, -OVERHANG, leg_h),
]

design = Design(
    name="_template",
    title="Sample frame",
    parts=parts,
    hardware=[
        Hardware("screw-5x80", 1, "24 used: frame joints"),
        Hardware("screw-4x40", 1, "20 used: top and shelf"),
    ],
    envelope=(1300, 700, 900),
    dims=[
        Dim("front", "x", 0, WIDTH, row=1),
        Dim("front", "z", 0, SHELF_Z, row=1),
        Dim("front", "z", rail_z, leg_h, row=1),
        Dim("side", "y", 0, DEPTH, row=1),
    ],
    notes=[
        "Sample only: it shows how a design is written, not a finished piece of furniture.",
        "Screw positions on the top assume the long rails are 44 mm thick.",
    ],
)
