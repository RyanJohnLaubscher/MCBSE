"""
L1 channels — four scalar values (resonance, curiosity, aversion, salience).

In this reference implementation each value is computed by counting fixed
keyword groups in the input and weighting them against a hand-chosen table
of "eigenfrequency" scalars. There is no spectral, signal-processing, or
biological computation here — the names follow the paper's vocabulary.
"""

import numpy as np
from typing import Dict, Any


class L1Channels:
    """
    Layer 1: four scalar affect-shaped channels (resonance, curiosity,
    aversion, salience). Heuristic — see module docstring.
    """
    
    def __init__(self):
        # Channel values 0.0 - 1.0 (frequency amplitude)
        self.resonance = 0.0      # Constructive interference with input
        self.curiosity = 0.0      # Drive to explore (most volatile)
        self.aversion = 0.0       # Repulsion signal
        self.salience = 0.0       # Attention weight
        
        # Decay rates (per processing cycle)
        self.decay_rates = {
            'curiosity': 0.15,    # Most volatile
            'resonance': 0.05,    # Moderate persistence
            'aversion': 0.08,     # Moderate decay
            'salience': 0.10      # Attention fades without reinforcement
        }
        
        # Eigenfrequencies (system's natural resonant frequencies)
        self.eigenfrequencies = {
            'catastrophe': 0.9,
            'beauty': 0.85,
            'contradiction': 0.8,
            'mystery': 0.75,
            'familiarity': 0.6,
            'novelty': 0.7
        }
    
    def process(self, input_data: Any, l2_state: Dict, l3_state: Dict) -> Dict[str, float]:
        """
        Process input through frequency resonance
        
        Core algorithm: Calculate interference between input signal
        and system's eigenfrequencies
        """
        # Extract frequency signature from input
        input_freq = self._extract_frequency(input_data)
        
        # Calculate resonance (constructive interference)
        self.resonance = self._calculate_resonance(input_freq)
        
        # Curiosity driven by unexplained resonance
        if self.resonance > 0.6 and l2_state.get('uncertainty_gauge', {}).get('confidence', 0) < 0.5:
            self.curiosity = min(1.0, self.curiosity + 0.3)
        
        # Aversion triggered by contradiction or threat patterns
        if l2_state.get('contradiction_spotter') == 'conflict_detected':
            self.aversion = min(1.0, self.aversion + 0.4)
        
        # Salience modulated by L3 noise separation
        if l3_state.get('noise_separator') == 'signal:clear':
            self.salience = min(1.0, self.resonance * 1.2)
        else:
            self.salience = self.resonance * 0.5
        
        return {
            'resonance': self.resonance,
            'curiosity': self.curiosity,
            'aversion': self.aversion,
            'salience': self.salience
        }
    
    def _extract_frequency(self, input_data: Any) -> Dict[str, float]:
        """
        Extract frequency components from input
        
        For text: semantic embeddings mapped to frequency space
        For images: visual features → frequency signatures
        """
        if isinstance(input_data, str):
            # Text processing: keywords map to eigenfrequencies
            freq_signature = {}
            text_lower = input_data.lower()
            
            keyword_mappings = {
                'catastrophe': ['disaster', 'volcano', 'eruption', 'destruction'],
                'beauty': ['beautiful', 'stunning', 'gorgeous', 'aesthetic'],
                'contradiction': ['but', 'however', 'although', 'despite'],
                'mystery': ['unknown', 'mysterious', 'strange', 'uncanny'],
                'familiarity': ['familiar', 'known', 'recognizable', 'typical'],
                'novelty': ['new', 'novel', 'unique', 'unprecedented']
            }
            
            for freq_type, keywords in keyword_mappings.items():
                score = sum(1 for kw in keywords if kw in text_lower) / max(len(keywords), 1)
                freq_signature[freq_type] = min(1.0, score)
            
            return freq_signature
        
        # Default: empty signature
        return {}
    
    def _calculate_resonance(self, input_freq: Dict[str, float]) -> float:
        """
        Calculate constructive interference between input and eigenfrequencies
        
        Resonance = sum of (input_amp * eigen_amp * phase_alignment) / normalization
        """
        if not input_freq:
            return 0.0
        
        total_resonance = 0.0
        for freq_type, input_amp in input_freq.items():
            if freq_type in self.eigenfrequencies:
                eigen_amp = self.eigenfrequencies[freq_type]
                # Constructive interference (simplified)
                interference = input_amp * eigen_amp
                total_resonance += interference
        
        # Normalize
        max_possible = sum(self.eigenfrequencies.values())
        return min(1.0, total_resonance / max_possible if max_possible > 0 else 0)
    
    def decay(self):
        """Apply temporal decay to volatile channels"""
        self.curiosity = max(0.0, self.curiosity - self.decay_rates['curiosity'])
        self.resonance = max(0.0, self.resonance - self.decay_rates['resonance'])
        self.aversion = max(0.0, self.aversion - self.decay_rates['aversion'])
        self.salience = max(0.0, self.salience - self.decay_rates['salience'])
    
    def satisfy_curiosity(self, satisfaction_level: float = 0.5):
        """
        Satisfy curiosity through finding answers
        
        This is the MCBSE learning mechanism—curiosity decay through
        resolution, not backpropagation
        """
        self.curiosity = max(0.0, self.curiosity - satisfaction_level)
        # Boost resonance for successful resolution
        self.resonance = min(1.0, self.resonance + 0.1)
