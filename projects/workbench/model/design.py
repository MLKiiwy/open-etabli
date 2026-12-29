"""Mobile workbench (établi · werkbank).

A frame of planed spruce 44×94 on four braked casters, a laminated plywood top with a replaceable
hardboard skin, a lower shelf, and two lift-off wings whose arms slide in under the top.

Datum: X = 0 at the left outside face of the frame, Y = 0 at its front face, Z = 0 at the floor.
Axes: X = width (left to right), Y = depth (front to back), Z = height. Millimetres.

How the frame goes together (every structural joint is face to face, glued and screwed):

- Each leg is an L of two boards. Board A (full height) stands behind a long rail; board B (shorter)
  stands behind an end rail. Long rails lap on A, end rails lap on B.
- The legs stand on a skid at each end. The casters screw under the skids, below the legs.
- The upper end rails sit one board lower than the long rails. A wing arm passes over an end rail,
  rests on the top of leg board B, and is held down by the underside of the bench top.
"""

from woodkit import Board, Cutout, Design, Dim, Fixture, Hardware, Hole, Notch, Panel, Text

# --- parameters --------------------------------------------------------------
TOP_W = 1500         # top, left to right
TOP_D = 750          # top, front to back
HEIGHT = 900         # floor to work surface
OVERHANG = 50        # top beyond the frame, all round (somewhere to put a clamp)
CASTER_H = 128       # build height of the caster in the catalogue; check the ones bought
CASTER_PLATE = (85, 105)   # its mounting plate, across and along the skid
CASTER_IN = 70       # centre of the plate from the end of the skid
WING = 550           # length of one wing; bench plus both wings stays inside a 2700 mm bay
ARM_IN = 400         # how far a wing arm reaches under the top

DOG_D = 20           # bench-dog holes
DOG_PITCH = 96
DOG_ROWS = 4

# Router insert plate the opening is cut for: the 298 × 235 × 9 mm size several makers share
# (sold as "Kreg format"). No plate is bought until there is a router; measure it before cutting.
PLATE_X = 235        # along X
PLATE_Y = 298        # along Y
PLATE_PLAY = 1       # the opening is this much larger than the plate, each way
PLATE_LEDGE = 15     # how far the lower layer stays in under the plate, all round

# Front vise hardware (catalogue: vise-front-small): a screw and two guide rods in a cast-iron
# carriage that bolts under the top, with a steel plate at the front. Sizes read from the shop's
# annotated photograph; measure the part bought before drilling for it.
VISE_X0 = 460        # left end of the vise blocks and of the wooden jaw
VISE_W = 250         # their length
VISE_PLATE = (180, 10, 44)       # front plate: along X, thickness, height
VISE_CARRIAGE = (180, 80, 42)    # carriage: along X, front to back, height
VISE_LENGTH = 300    # outer face of the plate to the ends of the rods
JAW_H = 140          # wooden jaw, from the work surface down

# --- stock -------------------------------------------------------------------
TIMBER = "vuren-44x94"
PLY = "plywood-pine-18"
SKIN = "hardboard-3"
T, W = 44, 94        # section of the timber
P, S = 18, 3         # thickness of the plywood and of the skin

# --- derived -----------------------------------------------------------------
FW = TOP_W - 2 * OVERHANG          # frame, outside
FD = TOP_D - 2 * OVERHANG
top_z = HEIGHT - (2 * P + S)       # underside of the top = top of legs A and of the long rails
skid_z = CASTER_H
leg_z = skid_z + T                 # legs and lower rails stand on the skids
arm_z = top_z - W                  # underside of wing arms and upper long rails
shelf_z = leg_z + W                # underside of the shelf

# --- frame parts -------------------------------------------------------------
# Every name and note the plan pack prints carries its French text: Text("English", fr="français").
LAP = [(22, 22), (72, 22), (22, 72), (72, 72)]          # four screws in a 94 × 94 lap


def lap_holes(far_end=True):
    holes = [Hole(x, y, d=5) for x, y in LAP]
    if far_end:
        holes += [Hole(-x, y, d=5) for x, y in LAP]
    return holes


# The skids run the full depth of the top, so the casters stand under its front and back edges.
# All its screws go in while the end frame lies flat, before the casters are fitted.
SKID_SCREWS = [(T + T / 2, 47),    # (y in the frame, across the skid): into leg board A
               (135, 66)]          # into leg board B
skid = Board(Text("skid", fr="patin"), TIMBER, TOP_D, axis="y", wide="x", step=2,
             holes=[*[Hole(s * (OVERHANG + y), x, d=5) for y, x in SKID_SCREWS for s in (1, -1)],
                    *[Hole(OVERHANG + y, T / 2, d=5) for y in (230, FD / 2, FD - 230)]],  # end rail
             note=Text(f"lies flat; caster plates centred {CASTER_IN} mm from each end, "
                       "holes marked through the plate",
                       fr=f"posé à plat ; platines de roulettes centrées à {CASTER_IN} mm de chaque bout, "
                          "trous tracés à travers la platine"))

leg_a = Board(Text("leg board A", fr="planche de pied A"), TIMBER, top_z - leg_z, axis="z", wide="x", step=1,
              holes=[*[Hole(x, 66, d=5) for x in (130, 250, 370, 490)],   # into the edge of B
                     Hole(-47, 47, d=10, note="wing pin, drilled in place")],
              note=Text("full height; carries the top", fr="pleine hauteur ; porte le plateau"))
leg_b = Board(Text("leg board B", fr="planche de pied B"), TIMBER, arm_z - leg_z, axis="z", wide="y", step=1,
              note=Text("one board shorter; a wing arm rests on it",
                        fr="plus courte d'une largeur de planche ; un bras de rallonge repose dessus"))

lower_long_rail = Board(Text("lower long rail", fr="traverse longue basse"), TIMBER, FW, step=3,
                        holes=[*lap_holes(), Hole(FW / 2, 25, d=5), Hole(FW / 2, 69, d=5)])
upper_long_rail = Board(Text("upper long rail", fr="traverse longue haute"), TIMBER, FW, step=5,
                        holes=[*lap_holes(),
                               *[Hole(s * (ARM_IN + T / 2), y, d=5) for s in (1, -1) for y in (25, 69)],
                               Hole(47, 47, d=10, note="wing pin, drilled in place"),
                               Hole(-47, 47, d=10, note="wing pin, drilled in place")])
end_rail = Board(Text("end rail", fr="traverse d'extrémité"), TIMBER, FD - 4 * T, axis="y", wide="z", step=2,
                 holes=lap_holes())
cross_rail = Board(Text("cross rail", fr="entretoise"), TIMBER, FD - 2 * T, axis="y", wide="z", step=3)

LEG_NOTCH = 2 * T + W
shelf = Panel(Text("shelf", fr="étagère"), PLY, (FW, FD), step=4,
              notches=[Notch(0, W, LEG_NOTCH, "near"), Notch(-W, W, LEG_NOTCH, "near"),
                       Notch(0, W, LEG_NOTCH, "far"), Notch(-W, W, LEG_NOTCH, "far")],
              holes=[*[Hole(x, y, d=4) for x in (150, 425, 975, 1250) for y in (22, -22)],
                     *[Hole(x, y, d=4) for x in (22, FW / 2, -22) for y in (230, FD / 2, FD - 230)]],
              note=Text("corners notched round the legs; screwed down, it squares the frame",
                        fr="coins entaillés autour des pieds ; une fois vissée, elle met l'ossature d'équerre"))

# --- top ---------------------------------------------------------------------
# Positions below are worked out in frame coordinates, then shifted into the panel.


def on_top(x, y):
    return x + OVERHANG, y + OVERHANG


# The vise closed: its plate sits in front of the wooden jaw, and its rods reach back under the top.
JAW_T = 2 * P                                  # the jaw is two layers of plywood offcut
vise_front = -OVERHANG - JAW_T - VISE_PLATE[1]  # y of the plate's outer face
vise_reach = vise_front + VISE_LENGTH           # y of the rod ends


def in_vise_zone(x, y):
    return VISE_X0 - DOG_D <= x <= VISE_X0 + VISE_W + DOG_D and y <= vise_reach + DOG_D


dog_cols = [x for x in range(ARM_IN + T + 18, FW - ARM_IN - T - 13, DOG_PITCH)]
dog_rows = [2 * T + T + 26 + i * DOG_PITCH for i in range(DOG_ROWS)]
dogs = [Hole(*on_top(x, y), d=DOG_D) for x in dog_cols for y in dog_rows if not in_vise_zone(x, y)]

# The router opening sits in the right-hand bay, between the wing arms.
plate_cx = (FW - ARM_IN + FW - 2 * T) / 2
plate_cy = FD / 2
plate_x0, plate_y0 = on_top(plate_cx - PLATE_X / 2, plate_cy - PLATE_Y / 2)
opening = Cutout(plate_x0 - PLATE_PLAY / 2, plate_y0 - PLATE_PLAY / 2,
                 PLATE_X + PLATE_PLAY, PLATE_Y + PLATE_PLAY, note="router insert plate")
opening_below = Cutout(plate_x0 + PLATE_LEDGE, plate_y0 + PLATE_LEDGE,
                       PLATE_X - 2 * PLATE_LEDGE, PLATE_Y - 2 * PLATE_LEDGE,
                       note="smaller than the plate: the rim left is the ledge it sits on")

rail_screws = [Hole(*on_top(x, y), d=4)
               for x in (100, 300, 500, 700, 900, 1100, 1300) for y in (T / 2, FD - T / 2)]
# Across each cross rail, with a screw beside each wing arm: the arm pushes up on the top there.
cross_screws = [Hole(*on_top(x, y), d=4)
                for x in (ARM_IN + T / 2, FW - ARM_IN - T / 2)
                for y in (2 * T + T / 2, FD / 2, FD - 2 * T - T / 2)]

top_lower = Panel(Text("top, lower layer", fr="plateau, couche inférieure"), PLY, (TOP_W, TOP_D), step=6,
                  holes=[*rail_screws, *cross_screws, *dogs], cutouts=[opening_below],
                  note=Text("screwed to the rails; dog holes drilled after the layers are glued",
                            fr="vissée aux traverses ; trous de butée percés après le collage des couches"))
top_upper = Panel(Text("top, upper layer", fr="plateau, couche supérieure"), PLY, (TOP_W, TOP_D), step=6,
                  holes=dogs, cutouts=[opening],
                  note=Text("glued (D4) and screwed onto the lower layer",
                            fr="collée (D4) et vissée sur la couche inférieure"))
top_skin = Panel(Text("top skin", fr="revêtement du plateau"), SKIN, (TOP_W, TOP_D), step=6,
                 holes=dogs, cutouts=[opening],
                 note=Text("screwed, not glued, so it can be renewed",
                           fr="vissé, non collé, pour pouvoir être remplacé"))

# --- wings -------------------------------------------------------------------
ARM_Y = 2 * T                      # an arm runs just behind leg board A
arm = Board(Text("wing arm", fr="bras de rallonge"), TIMBER, WING + OVERHANG + ARM_IN, step=7,
            holes=[Hole(-(ARM_IN - 47), 47, d=10, note="wing pin, drilled in place")])
wing_lower = Panel(Text("wing, lower layer", fr="rallonge, couche inférieure"), PLY, (WING, TOP_D), step=7,
                   holes=[Hole(x, y, d=4) for x in (60, 200, 340, 480)
                          for y in (OVERHANG + ARM_Y + T / 2, -(OVERHANG + ARM_Y + T / 2))],
                   note=Text("screwed to the two arms", fr="vissée aux deux bras"))
wing_upper = Panel(Text("wing, upper layer", fr="rallonge, couche supérieure"), PLY, (WING, TOP_D), step=7)
wing_skin = Panel(Text("wing skin", fr="revêtement de rallonge"), SKIN, (WING, TOP_D), step=7)

# --- vise ---------------------------------------------------------------------
# Two blocks carry the hardware: one under the top, behind the long rail, lowers the carriage so the
# rods pass through the middle of the rail; one on the front of the rail backs the work. The rod and
# screw holes through the rail and the front block are marked from the hardware, not drawn here.
vise_block = Board(Text("vise block", fr="cale de presse"), TIMBER, VISE_W, step=8,
                   note=Text("one under the top for the carriage, one on the front of the long rail",
                             fr="une sous le plateau pour le chariot, une sur la face avant de la traverse longue"))
vise_jaw = Panel(Text("vise jaw layer", fr="couche de mors de presse"), PLY, (VISE_W, JAW_H), step=8,
                 note=Text("two glued together make the moving jaw; cut from offcuts",
                           fr="deux couches collées forment le mors mobile ; prises dans les chutes"))

# --- placement ---------------------------------------------------------------
RIGHT = FW - T                     # x of a 44 mm part against the right end
BACK = FD - T


def legs():
    out = []
    for x_a, x_b, wide in ((0, T, "x"), (FW - W, FW - 2 * T, "-x")):
        out += [leg_a.placed(x_a, T, leg_z, wide=wide),
                leg_b.placed(x_b, 2 * T, leg_z),
                leg_a.placed(x_a, BACK - T, leg_z, wide=wide),
                leg_b.placed(x_b, BACK - T - W, leg_z)]
    return out


def wing(x_panel, x_arm, axis):
    return [arm.placed(x_arm, ARM_Y, arm_z, axis=axis),
            arm.placed(x_arm, FD - ARM_Y - T, arm_z, axis=axis),
            wing_lower.placed(x_panel, -OVERHANG, top_z, axis=axis),
            wing_upper.placed(x_panel, -OVERHANG, top_z + P, axis=axis),
            wing_skin.placed(x_panel, -OVERHANG, top_z + 2 * P, axis=axis)]


parts = [
    *legs(),
    skid.placed(0, -OVERHANG, skid_z),
    skid.placed(FW - W, -OVERHANG, skid_z, wide="-x"),
    end_rail.placed(0, 2 * T, leg_z),
    end_rail.placed(RIGHT, 2 * T, leg_z),
    end_rail.placed(0, 2 * T, arm_z - W, step=5),       # the upper ones go on after the shelf
    end_rail.placed(RIGHT, 2 * T, arm_z - W, step=5),
    lower_long_rail.placed(0, 0, leg_z),
    lower_long_rail.placed(0, BACK, leg_z),
    cross_rail.placed((FW - T) / 2, T, leg_z),
    shelf.placed(0, 0, shelf_z),
    upper_long_rail.placed(0, 0, arm_z),
    upper_long_rail.placed(0, BACK, arm_z),
    cross_rail.placed(ARM_IN, T, arm_z),
    cross_rail.placed(FW - ARM_IN - T, T, arm_z),
    top_lower.placed(-OVERHANG, -OVERHANG, top_z),
    top_upper.placed(-OVERHANG, -OVERHANG, top_z + P),
    top_skin.placed(-OVERHANG, -OVERHANG, top_z + 2 * P),
    *wing(-OVERHANG - WING, -OVERHANG - WING, "x"),
    *wing(FW + OVERHANG, FW - ARM_IN, "-x"),
    vise_block.placed(VISE_X0, T, top_z - T, wide="y"),          # flat, under the top
    vise_block.placed(VISE_X0, -T, arm_z),                       # on edge, on the front of the rail
    vise_jaw.placed(VISE_X0, -OVERHANG - P, HEIGHT - JAW_H, wide="z"),
    vise_jaw.placed(VISE_X0, -OVERHANG - JAW_T, HEIGHT - JAW_H, wide="z"),
]

casters = [Fixture("caster", at=(x + (W - CASTER_PLATE[0]) / 2, y - CASTER_PLATE[1] / 2, 0),
                   size=(*CASTER_PLATE, CASTER_H), step=2)
           for x in (0, FW - W)
           for y in (-OVERHANG + CASTER_IN, FD + OVERHANG - CASTER_IN)]

vise_x = VISE_X0 + (VISE_W - VISE_PLATE[0]) / 2
carriage_z = top_z - T - VISE_CARRIAGE[2]
vise = [Fixture("vise carriage and rods", at=(vise_x, T, carriage_z),
                size=(VISE_CARRIAGE[0], vise_reach - T, VISE_CARRIAGE[2]), step=8),
        Fixture("vise front plate", at=(vise_x, vise_front, carriage_z),
                size=(VISE_PLATE[0], VISE_PLATE[1], VISE_PLATE[2]), step=8)]

design = Design(
    name="workbench",
    title=Text("Mobile workbench", fr="Établi mobile"),
    parts=parts,
    hardware=[
        Hardware("caster-100-brake-150kg", 4),
        Hardware("vise-front-small", 1),
        Hardware("vise-handle", 1),
        Hardware("bench-dogs-20", 1,
                 Text("one set of four",
                      fr="un jeu de quatre")),
        Hardware("bolt-m10x120", 1,
                 Text("four are used, as wing pins",
                      fr="quatre servent de goupilles de rallonge")),
        Hardware("screw-5x80", 1,
                 Text("about 110 used: every joint of the frame",
                      fr="environ 110 utilisées : tous les assemblages de l'ossature")),
        Hardware("screw-4x40", 1,
                 Text("about 55 used: lower top layer, shelf, wing panels to their arms",
                      fr="environ 55 utilisées : couche inférieure du plateau, étagère, panneaux de rallonge sur leurs bras")),
        Hardware("screw-4x30", 1,
                 Text("about 65 used: upper layers onto lower layers while the glue sets",
                      fr="environ 65 utilisées : couches supérieures sur les couches inférieures pendant la prise de la colle")),
        Hardware("screw-3.5x16", 1,
                 Text("about 45 used: the skins",
                      fr="environ 45 utilisées : les revêtements")),
        Hardware("screw-5x40", 1,
                 Text("16 used: caster plates; add washers if the heads pass through",
                      fr="16 utilisées : platines de roulettes ; ajouter des rondelles si les têtes passent à travers")),
        Hardware("glue-d4", 1,
                 Text("top and wing layers, leg and rail laps",
                      fr="couches du plateau et des rallonges, recouvrements des pieds et des traverses")),
    ],
    envelope=(2700, 1000, HEIGHT),
    ground=0,
    fixtures=[*casters, *vise],
    dims=[
        Dim("front", "x", 0, FW, row=1),
        Dim("front", "x", -OVERHANG, TOP_W - OVERHANG, row=2),
        Dim("front", "x", -OVERHANG - WING, -OVERHANG, row=1),
        Dim("front", "x", FW + OVERHANG, FW + OVERHANG + WING, row=1),
        Dim("front", "z", 0, skid_z, row=1),
        Dim("front", "z", shelf_z + P, arm_z, row=1),
        Dim("front", "z", arm_z, HEIGHT, row=1),
        Dim("front", "z", 0, shelf_z + P, row=2),
        Dim("side", "y", 0, FD, row=1),
        Dim("side", "z", 0, skid_z, row=1),
        Dim("side", "z", arm_z - W, arm_z, row=1),
        Dim("side", "z", arm_z, top_z, row=1),
        Dim("top", "x", 0, ARM_IN, row=1),
        Dim("top", "x", FW - ARM_IN, FW, row=1),
        Dim("top", "x", VISE_X0, VISE_X0 + VISE_W, row=1),
        Dim("top", "y", 0, FD, row=1),
    ],
    notes=[
        Text("Glue (D3 at least) and screw every lap between a rail and a leg board, and the two boards "
             "of each leg. Screws alone let a frame on casters rack.",
             fr="Coller (D3 au minimum) et visser chaque recouvrement entre une traverse et une planche de "
                "pied, ainsi que les deux planches de chaque pied. Avec des vis seules, une ossature sur "
                "roulettes se déforme en parallélogramme."),
        Text("Assembly follows the step numbers in model.scad: 1 the four L-shaped legs; 2 the two end "
             "frames, flat on the ground: legs, lower end rail, skid, casters; 3 the lower long rails and "
             "their cross rail; 4 the shelf, lowered in while no upper rail is in its way; 5 the upper "
             "end rails, long rails and cross rails; 6 the top; 7 the wings; 8 the vise.",
             fr="Le montage suit les numéros d'étape de model.scad : 1 les quatre pieds en L ; 2 les deux "
                "cadres d'extrémité, à plat au sol : pieds, traverse d'extrémité basse, patin, roulettes ; "
                "3 les traverses longues basses et leur entretoise ; 4 l'étagère, descendue tant qu'aucune "
                "traverse haute ne gêne ; 5 les traverses d'extrémité hautes, les traverses longues hautes "
                "et les entretoises ; 6 le plateau ; 7 les rallonges ; 8 la presse."),
        Text(f"Leg lengths assume casters {CASTER_H} mm high. Measure the casters bought; if they differ, "
             "change CASTER_H in design.py and rebuild before cutting the legs.",
             fr=f"La longueur des pieds suppose des roulettes de {CASTER_H} mm de haut. Mesurer les "
                "roulettes achetées ; si elles diffèrent, changer CASTER_H dans design.py et reconstruire "
                "avant de couper les pieds."),
        Text("Casters: screw the plates under the skids with four screws each, marking the holes through "
             "the plate. The grey boxes in the drawings stand for the casters.",
             fr="Roulettes : visser les platines sous les patins avec quatre vis chacune, en traçant les "
                "trous à travers la platine. Les boîtes grises des dessins représentent les roulettes."),
        Text("Top: screw the lower layer to the rails, glue (D4) and screw the upper layer onto it, fit "
             "the skin, then drill the dog holes through all three in one go with a drill guide.",
             fr="Plateau : visser la couche inférieure aux traverses, coller (D4) et visser la couche "
                "supérieure dessus, poser le revêtement, puis percer les trous de butée à travers les trois "
                "en une seule fois avec un guide de perçage."),
        Text("Router opening: cut each layer before gluing, with the jigsaw from a starter hole in each "
             "corner. The rim of the lower layer is the ledge. Until a router is bought, the offcuts of "
             "the upper layer and the skin, screwed down on the ledge, fill the opening. A plate is "
             "thinner than the ledge is deep: it stands on screws driven into the ledge and set to height.",
             fr="Ouverture pour la défonceuse : découper chaque couche avant le collage, à la scie sauteuse "
                "à partir d'un trou d'amorce dans chaque coin. Le bord de la couche inférieure forme la "
                "feuillure d'appui. Tant qu'aucune défonceuse n'est achetée, les chutes de la couche "
                "supérieure et du revêtement, vissées sur cet appui, bouchent l'ouverture. Une plaque est "
                "plus mince que l'appui n'est profond : elle repose sur des vis plantées dans l'appui et "
                "réglées en hauteur."),
        Text("Vise: the blocks, jaw and grey boxes show where it goes. With the hardware in hand, drill "
             "through the front block and the long rail for the two rods and the screw, bolt the carriage "
             "under its block, and screw the plate to the wooden jaw. Pack the face of the front block "
             "out flush with the edge of the top (two layers of skin offcut).",
             fr="Presse : les cales, le mors et les boîtes grises montrent son emplacement. Une fois le "
                "mécanisme en main, percer la cale avant et la traverse longue pour les deux tiges et la "
                "vis, boulonner le chariot sous sa cale, et visser la platine au mors en bois. Caler la "
                "face de la cale avant pour l'amener à fleur du chant du plateau (deux épaisseurs de chute "
                "de revêtement)."),
        Text("Wing arms are drawn the same height as the gap they slide into. Sand their top edge until "
             "they slide; the wing then sits a little low at its outer end, never proud of the top.",
             fr="Les bras de rallonge sont dessinés à la même hauteur que le logement où ils coulissent. "
                "Poncer leur chant supérieur jusqu'à ce qu'ils coulissent ; la rallonge est alors un peu "
                "basse à son extrémité extérieure, jamais en saillie au-dessus du plateau."),
        Text("Wing pins: with a wing in place, drill 10 mm through the upper long rail and leg board A "
             "into the arm, and push a bolt in as a pin. The holes are drawn where they end up.",
             fr="Goupilles de rallonge : la rallonge en place, percer à 10 mm à travers la traverse longue "
                "haute et la planche de pied A jusque dans le bras, et y glisser un boulon en guise de "
                "goupille. Les trous sont dessinés là où ils aboutissent."),
        Text("Wings carry work, not people. Weight on the outer edge of a wing can tip the bench.",
             fr="Les rallonges portent des pièces, pas des personnes. Un poids sur le bord extérieur d'une "
                "rallonge peut faire basculer l'établi."),
        Text("The upper end rails sit one board below the top: clamps can hang on them.",
             fr="Les traverses d'extrémité hautes sont une largeur de planche sous le plateau : des "
                "serre-joints peuvent s'y accrocher."),
        Text("Outdoors under a roof: seal every sheet edge and all end grain, and finish every face, "
             "before the skin goes on. The skin itself is renewed when worn.",
             fr="En extérieur sous abri : étanchéifier tous les chants de panneaux et tout le bois de bout, "
                "et appliquer la finition sur toutes les faces, avant de poser le revêtement. Le revêtement "
                "lui-même se remplace quand il est usé."),
    ],
)
