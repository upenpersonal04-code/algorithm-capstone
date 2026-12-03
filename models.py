"""Phase 1 - Data design: the Parcel record used by every other module."""
from dataclasses import dataclass


@dataclass
class Parcel:
    pid: int        # parcel id
    weight: int     # kg
    value: int      # priority score (higher = more important)
    deadline: int   # hours (lower = more urgent)
    dest: int       # delivery node in the graph (node 0 = depot)
