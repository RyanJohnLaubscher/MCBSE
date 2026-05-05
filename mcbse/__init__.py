"""
MCBSE: Multi-Channel Biosemiotic Engine
Frequency-based cognitive architecture for transparent, affective AI

UK Patent Pending 2604079.0
Inventor: Ryan John Laubscher
"""

from .engine import CognitiveEngine
from .channels.l1_core import L1Channels
from .channels.l2_specialist import L2Channels
from .channels.l3_meta import L3Channels

__version__ = "0.1.0"
__author__ = "Ryan John Laubscher"
__patent__ = "UK 2604079.0 (Pending)"

__all__ = [
    "CognitiveEngine",
    "L1Channels", 
    "L2Channels",
    "L3Channels"
]