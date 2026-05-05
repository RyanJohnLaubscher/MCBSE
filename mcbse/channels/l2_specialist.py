"""
L2 channels — five interpretation-shaped values (why_why_why,
emotional_archaeologist, contradiction_spotter, uncertainty_gauge,
proof_compass). All five are keyword / substring heuristics; see
RELEASE_STATUS.md. The 'calibrated': True flag on uncertainty_gauge is
metadata, not a calibration result.
"""

from typing import Dict, Any, List, Optional


class L2Channels:
    """
    Layer 2: Specialist interpretive channels
    
    These provide deep processing capabilities built on top of L1 affect
    """
    
    def __init__(self):
        self.why_why_why = {'causal_depth': 'surface', 'active': False}
        self.emotional_archaeologist = {'complex_state': 'neutral', 'sediment': []}
        self.contradiction_spotter = 'no_conflict'
        self.uncertainty_gauge = {'confidence': 0.5, 'entropy': 0.5}
        self.proof_compass = 'unknown'
        
        # Decay focused on active processes
        self.active_depth = 0
    
    def process(self, input_data: Any, l3_state: Dict, context: Dict) -> Dict[str, Any]:
        """
        L2 processing: Deep interpretation and analysis
        """
        # Why-why-why: Recursive causal probing
        self.why_why_why = self._probe_causality(input_data, context)
        
        # Emotional archaeology: Excavate past contexts
        self.emotional_archaeologist = self._excavate_sediment(input_data, context)
        
        # Contradiction detection
        self.contradiction_spotter = self._detect_contradiction(input_data, context)
        
        # Uncertainty quantification
        self.uncertainty_gauge = self._measure_uncertainty(input_data, l3_state)
        
        # Provability assessment
        self.proof_compass = self._assess_provability(input_data)
        
        return {
            'why_why_why': self.why_why_why,
            'emotional_archaeologist': self.emotional_archaeologist,
            'contradiction_spotter': self.contradiction_spotter,
            'uncertainty_gauge': self.uncertainty_gauge,
            'proof_compass': self.proof_compass
        }
    
    def _probe_causality(self, input_data: Any, context: Dict) -> Dict:
        """
        Why-why-why channel: Recursive causal depth probing
        
        Goes 3 levels deep: Why? → Why that? → Why that?
        """
        if not isinstance(input_data, str):
            return {'causal_depth': 'surface', 'active': False}
        
        # Detect causal triggers
        causal_markers = ['because', 'why', 'reason', 'cause', 'led to', 'resulted in']
        has_causal = any(marker in input_data.lower() for marker in causal_markers)
        
        if not has_causal:
            return {'causal_depth': 'surface', 'active': False}
        
        # Determine depth based on context complexity
        prior_questions = context.get('prior_questions', [])
        depth_levels = ['surface', 'shallow', 'deep']
        
        # Count consecutive why-type queries in context
        why_count = sum(1 for q in prior_questions if 'why' in q.lower())
        depth = depth_levels[min(why_count, 2)]
        
        return {
            'causal_depth': depth,
            'active': True,
            'chain_length': why_count + 1
        }
    
    def _excavate_sediment(self, input_data: Any, context: Dict) -> Dict:
        """
        Emotional archaeologist: Excavate emotional sediment from prior contexts
        
        Like geological strata, emotions layer over time. This channel
        digs through historical contexts to find resonant patterns.
        """
        sediment = []
        prior_contexts = context.get('history', [])
        
        if not prior_contexts:
            return {'complex_state': 'neutral', 'sediment': []}
        
        # Look for emotional echoes
        current_text = str(input_data).lower()
        for past_ctx in prior_contexts[-5:]:  # Last 5 contexts
            past_text = str(past_ctx.get('input', '')).lower()
            
            # Shared emotional markers indicate sediment
            emotion_words = ['beautiful', 'tragic', 'mysterious', 'violent', 'peaceful']
            shared_emotions = [w for w in emotion_words if w in current_text and w in past_text]
            
            if shared_emotions:
                sediment.append({
                    'emotional_resonance': shared_emotions,
                    'context_age': past_ctx.get('timestamp', 'unknown'),
                    'layer_depth': len(sediment) + 1
                })
        
        # Determine complex state from sediment
        if len(sediment) >= 3:
            complex_state = 'deeply_layered'
        elif len(sediment) >= 1:
            complex_state = 'resonant_history'
        else:
            complex_state = 'novel'
        
        return {
            'complex_state': complex_state,
            'sediment': sediment,
            'excavation_depth': len(prior_contexts)
        }
    
    def _detect_contradiction(self, input_data: Any, context: Dict) -> str:
        """
        Contradiction spotter: Detect logical and conceptual conflicts
        
        Returns: 'no_conflict', 'conflict_detected', 'apparent_paradox'
        """
        if not isinstance(input_data, str):
            return 'no_conflict'
        
        text = input_data.lower()
        
        # Explicit contradiction markers
        contradiction_pairs = [
            (['is', 'was'], ['is not', 'was not', "isn't", "wasn't"]),
            (['all', 'every'], ['some', 'none', 'not all']),
            (['beautiful', 'gorgeous'], ['ugly', 'hideous']),
            (['peaceful', 'calm'], ['violent', 'chaotic'])
        ]
        
        for affirmatives, negatives in contradiction_pairs:
            has_aff = any(a in text for a in affirmatives)
            has_neg = any(n in text for n in negatives)
            if has_aff and has_neg:
                return 'conflict_detected'
        
        # Check against prior context for contradictions
        prior = context.get('prior_statements', [])
        if prior:
            last_statement = str(prior[-1]).lower()
            # Simple: check for negation flips
            if ('is ' in text and 'is not' in last_statement) or \
               ('is not' in text and 'is ' in last_statement):
                return 'conflict_detected'
        
        return 'no_conflict'
    
    def _measure_uncertainty(self, input_data: Any, l3_state: Dict) -> Dict:
        """
        Uncertainty gauge: Explicit epistemic confidence metric
        
        Unlike softmax overconfidence, this is calibrated uncertainty
        """
        confidence = 0.5  # Default: complete uncertainty
        
        # Certainty markers in text
        if isinstance(input_data, str):
            certain_markers = ['definitely', 'certainly', 'absolutely', 'proven']
            uncertain_markers = ['maybe', 'perhaps', 'possibly', 'unclear', 'unknown']
            
            cert_count = sum(1 for m in certain_markers if m in input_data.lower())
            uncert_count = sum(1 for m in uncertain_markers if m in input_data.lower())
            
            # Adjust confidence
            confidence = 0.5 + (cert_count * 0.1) - (uncert_count * 0.15)
            confidence = max(0.0, min(1.0, confidence))
        
        # L3 noise separation affects uncertainty
        if l3_state.get('noise_separator') == 'signal:clear':
            confidence = min(1.0, confidence + 0.2)
        elif l3_state.get('noise_separator') == 'noise:high':
            confidence = max(0.0, confidence - 0.3)
        
        # Calculate entropy (higher = more uncertain)
        entropy = 1.0 - confidence
        
        return {
            'confidence': round(confidence, 3),
            'entropy': round(entropy, 3),
            'calibrated': True  # Unlike softmax!
        }
    
    def _assess_provability(self, input_data: Any) -> str:
        """
        Proof compass: Determine if statement is provable
        
        Returns: 'yes', 'no', 'unknown', 'undecidable'
        """
        if not isinstance(input_data, str):
            return 'unknown'
        
        text = input_data.lower()
        
        # Provable statements (empirical claims)
        empirical_markers = ['measured', 'observed', 'recorded', 'data shows']
        if any(m in text for m in empirical_markers):
            return 'yes'
        
        # Unprovable (subjective/aesthetic)
        subjective_markers = ['beautiful', 'ugly', 'better', 'worse', 'preferable']
        if any(m in text for m in subjective_markers):
            return 'no'  # Not provable, only arguable
        
        # Speculative
        speculative_markers = ['might', 'could', 'possibly', 'hypothetically']
        if any(m in text for m in speculative_markers):
            return 'unknown'
        
        return 'unknown'
    
    def decay(self):
        """Decay active processes"""
        # Reset why_why_why if not actively probing
        if not self.why_why_why.get('active', False):
            self.why_why_why = {'causal_depth': 'surface', 'active': False}
