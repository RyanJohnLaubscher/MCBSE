"""
L3 channels — three pattern-shaped values (noise_separator,
invariant_tracker, duality_detector). Implementation: token-set Jaccard
overlap, variance over recent L1 resonance values, and a substring search
for paradox markers. Heuristic; see RELEASE_STATUS.md.
"""

from typing import Dict, Any, List
from collections import deque


class L3Channels:
    """
    Layer 3: Meta-cognitive pattern extraction
    
    These channels operate on the output of L2 processing to extract
    stable patterns and manage high-level cognitive strategies.
    """
    
    def __init__(self, history_length: int = 10):
        self.noise_separator = 'signal:unclear'
        self.invariant_tracker = {'invariant': 'none', 'stability': 0.0}
        self.duality_detector = {'duality': 'inactive', 'conflicting_interpretations': []}
        
        # History for pattern detection
        self.history = deque(maxlen=history_length)
        self.stability_window = 5
    
    def process(self, input_data: Any, engine_history: List) -> Dict[str, Any]:
        """
        L3 processing: Extract patterns from fluctuating inputs
        """
        # Update history
        self.history.append({
            'input': input_data,
            'timestamp': len(self.history)
        })
        
        # Separate signal from noise
        self.noise_separator = self._separate_noise(input_data)
        
        # Track invariants across history
        self.invariant_tracker = self._track_invariants(engine_history)
        
        # Detect dual interpretations
        self.duality_detector = self._detect_duality(input_data, engine_history)
        
        return {
            'noise_separator': self.noise_separator,
            'invariant_tracker': self.invariant_tracker,
            'duality_detector': self.duality_detector
        }
    
    def _separate_noise(self, input_data: Any) -> str:
        """
        Noise separator: Distinguish meaningful signal from random fluctuation
        
        Uses frequency stability over time as discrimination criterion
        """
        if len(self.history) < 3:
            return 'signal:unclear'
        
        # Calculate signal stability
        recent = list(self.history)[-3:]
        
        # For text: check if keywords persist
        if isinstance(input_data, str):
            current_keywords = set(input_data.lower().split())
            
            persistence_scores = []
            for past in recent[:-1]:  # Compare to prior
                past_text = str(past.get('input', '')).lower()
                past_keywords = set(past_text.split())
                
                if current_keywords and past_keywords:
                    overlap = len(current_keywords & past_keywords)
                    persistence = overlap / len(current_keywords | past_keywords)
                    persistence_scores.append(persistence)
            
            if persistence_scores:
                avg_persistence = sum(persistence_scores) / len(persistence_scores)
                
                if avg_persistence > 0.6:
                    return 'signal:clear'
                elif avg_persistence < 0.3:
                    return 'noise:high'
        
        return 'signal:unclear'
    
    def _track_invariants(self, engine_history: List) -> Dict:
        """
        Invariant tracker: Find stable patterns across fluctuating channel states
        
        Like finding the melody in a changing harmonic progression
        """
        if len(engine_history) < self.stability_window:
            return {'invariant': 'insufficient_data', 'stability': 0.0}
        
        # Extract L1 resonance values from recent history
        recent_states = engine_history[-self.stability_window:]
        resonance_values = []
        
        for state in recent_states:
            if hasattr(state, 'L1'):
                resonance_values.append(state.L1.get('resonance', 0.0))
        
        if not resonance_values:
            return {'invariant': 'none', 'stability': 0.0}
        
        # Calculate stability (low variance = high stability)
        mean_res = sum(resonance_values) / len(resonance_values)
        variance = sum((r - mean_res) ** 2 for r in resonance_values) / len(resonance_values)
        stability = 1.0 - min(1.0, variance * 4)  # Normalize
        
        # Determine invariant type based on stability and mean
        if stability > 0.7:
            if mean_res > 0.8:
                invariant = 'strong_resonance'
            elif mean_res > 0.5:
                invariant = 'moderate_interest'
            else:
                invariant = 'stable_disinterest'
        elif stability < 0.3:
            invariant = 'fluctuating'
        else:
            invariant = 'emerging_pattern'
        
        return {
            'invariant': invariant,
            'stability': round(stability, 3),
            'mean_resonance': round(mean_res, 3),
            'variance': round(variance, 3)
        }
    
    def _detect_duality(self, input_data: Any, engine_history: List) -> Dict:
        """
        Duality detector: Hold conflicting interpretations simultaneously
        
        Unlike forced choice (softmax), MCBSE can maintain multiple
        valid interpretations in superposition.
        """
        interpretations = []
        
        # Check for explicit contradiction in recent processing
        if len(engine_history) >= 2:
            recent_l2 = []
            for state in engine_history[-2:]:
                if hasattr(state, 'L2'):
                    recent_l2.append(state.L2)
            
            # Look for contradiction spotter changes
            if len(recent_l2) >= 2:
                curr_contra = recent_l2[-1].get('contradiction_spotter')
                prev_contra = recent_l2[-2].get('contradiction_spotter')
                
                if curr_contra == 'conflict_detected' or prev_contra == 'conflict_detected':
                    interpretations.append('conflict_present')
        
        # Check for ambiguity markers in input
        if isinstance(input_data, str):
            text = input_data.lower()
            
            # Paradox markers
            paradox_indicators = [
                'both', 'either', 'or', 'neither', 'yet', 'still',
                'beautiful disaster', 'terrible beauty'
            ]
            
            for indicator in paradox_indicators:
                if indicator in text:
                    interpretations.append(f'ambiguity:{indicator}')
        
        # Determine duality state
        if len(interpretations) >= 2:
            duality_state = 'active'
        elif len(interpretations) == 1:
            duality_state = 'potential'
        else:
            duality_state = 'inactive'
        
        return {
            'duality': duality_state,
            'conflicting_interpretations': interpretations,
            'superposition_depth': len(interpretations)
        }
