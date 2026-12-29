"""woodkit — turn a data-first woodworking design into a plan pack.

A design is a list of parts. A part is an axis-aligned box cut from a stock item
(a board section or a sheet), with optional holes, notches and cut-outs. Everything else —
cut list, shopping list, drawings, 3D model — is generated from that list.

All dimensions are millimetres. Axes: X = width, Y = depth, Z = height.
"""

from .i18n import Text
from .model import Board, Cutout, Design, Dim, Fixture, Hardware, Hole, Notch, Panel, Part

__version__ = "0.1.0"

__all__ = ["Board", "Panel", "Part", "Hole", "Notch", "Cutout", "Hardware", "Fixture", "Dim", "Design", "Text", "__version__"]
