"""
MCBSE reference engine.

Pipeline that wires the L1/L2/L3 heuristic channels described in the paper
(UK Patent Application 2604079.0) into a single ``CognitiveEngine.process``
call. The channel implementations in this repo are keyword/heuristic
scoring functions, not signal-processing primitives — see RELEASE_STATUS.md.
"""

import time
from typing import Dict, Any, List, Optional
from dataclasses import dataclass

from .channels.l1_core import L1Channels
from .channels.l2_specialist import L2Channels
from .channels.l3_meta import L3Channels


@dataclass
class ChannelState:
    """Snapshot of all channel values at processing moment"""
    L1: Dict[str, float]
    L2: Dict[str, Any]
    L3: Dict[str, Any]
    timestamp: float


class CognitiveEngine:
    """
    Reference pipeline that runs input through the L3 → L2 → L1 channels
    and applies the cross-channel modulation rules from the paper. The
    channels themselves are heuristic; see RELEASE_STATUS.md.
    """
    
    def __init__(self, config: Optional[Dict] = None):
        """
        Args:
            config: Reserved for future use. Stored on ``self.config`` but
                NOT consumed in v0.1 — channels use hard-coded
                eigenfrequencies, decay rates, and modulation weights.
                See ``mcbse.config.MCBSEConfig`` for the planned schema.
        """
        self.config = config or {}
        self.history: List[ChannelState] = []
        # Initialize channel layers
        self.l1 = L1Channels()
        self.l2 = L2Channels()
        self.l3 = L3Channels()

        # Cross-channel modulation weights (hard-coded; see __init__ note)
        self.modulation_matrix = self._init_modulation()
    
    def _init_modulation(self) -> Dict[str, Dict[str, float]]:
        """Initialize how channels influence each other"""
        return {
            'L1': {
                'resonance_amplifies_salience': 0.3,
                'aversion_suppresses_curiosity': 0.5,
                'curiosity_drives_exploration': 0.4
            },
            'L2': {
                'high_uncertainty_boosts_why_why_why': 0.3,
                'contradiction_triggers_emotional_archaeology': 0.4
            },
            'L3': {
                'duality_enables_noise_separation': 0.2
            }
        }
    
    def process(self, input_data: Any, context: Optional[Dict] = None) -> ChannelState:
        """
        Main processing pipeline: Input → L3 → L2 → L1 → Retrieval
        
        Args:
            input_data: Text, image features, or structured data
            context: Prior context for emotional archaeology
            
        Returns:
            ChannelState: Complete snapshot of all channel values
        """
        context = context or {}
        
        # L3: Meta-cognitive pattern extraction (top-down priming)
        l3_state = self.l3.process(input_data, self.history)
        
        # L2: Specialist interpretation
        l2_state = self.l2.process(input_data, l3_state, context)
        
        # L1: Core affect resonance (bottom-up activation)
        l1_state = self.l1.process(input_data, l2_state, l3_state)
        
        # Cross-channel modulation
        self._apply_modulation(l1_state, l2_state, l3_state)
        
        # Package state
        state = ChannelState(
            L1=l1_state,
            L2=l2_state,
            L3=l3_state,
            timestamp=time.time()
        )
        
        self.history.append(state)
        
        # Decay volatile channels
        self._temporal_decay()
        
        return state
    
    def _apply_modulation(self, l1: Dict, l2: Dict, l3: Dict):
        """Apply cross-channel influences"""
        # Resonance amplifies salience
        if l1['resonance'] > 0.7:
            l1['salience'] = min(1.0, l1['salience'] + self.modulation_matrix['L1']['resonance_amplifies_salience'])
        
        # Aversion suppresses curiosity
        if l1['aversion'] > 0.6:
            l1['curiosity'] *= (1 - self.modulation_matrix['L1']['aversion_suppresses_curiosity'])
        
        # High uncertainty triggers deep causal probing
        if isinstance(l2.get('uncertainty_gauge'), dict) and l2['uncertainty_gauge'].get('confidence', 1.0) < 0.3:
            l2['why_why_why'] = {'causal_depth': 'deep', 'active': True}
    
    def _temporal_decay(self):
        """Decay volatile channel values over time"""
        self.l1.decay()
        self.l2.decay()
        # L3 tracks invariants—minimal decay
    
    def retrieve(self, query: str, min_resonance: float = 0.5) -> List[Dict]:
        """
        Placeholder. Resonance-based retrieval is not implemented in this
        scaffold release; this method always returns an empty list.

        For image similarity, see ``mcbse.retrieval.semantic_bridge``
        (independent OpenCV ORB matcher).
        """
        return []
    
    def get_channel_report(self) -> str:
        """Human-readable channel state report"""
        if not self.history:
            return "No processing history"
        
        latest = self.history[-1]
        report = []
        report.append("=== MCBSE Channel Report ===\n")
        
        report.append("L1 Core Affect:")
        for channel, value in latest.L1.items():
            bar = "█" * int(value * 10) + "░" * (10 - int(value * 10))
            report.append(f"  {channel:12} [{bar}] {value:.2f}")
        
        report.append("\nL2 Specialist:")
        for channel, value in latest.L2.items():
            report.append(f"  {channel:20} {value}")
        
        report.append("\nL3 Meta-Cognitive:")
        for channel, value in latest.L3.items():
            report.append(f"  {channel:15} {value}")
        
        return "\n".join(report)
