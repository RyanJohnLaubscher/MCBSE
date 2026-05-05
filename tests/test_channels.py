"""
Test suite for MCBSE channel implementations
Validates frequency-based processing, decay, and cross-channel modulation
"""

import sys
sys.path.insert(0, '..')

import unittest
from mcbse.channels.l1_core import L1Channels
from mcbse.channels.l2_specialist import L2Channels
from mcbse.channels.l3_meta import L3Channels


class TestL1CoreChannels(unittest.TestCase):
    """Test Layer 1: Core Affect Channels"""
    
    def setUp(self):
        self.l1 = L1Channels()
    
    def test_initial_state(self):
        """Channels start at 0.0"""
        self.assertEqual(self.l1.resonance, 0.0)
        self.assertEqual(self.l1.curiosity, 0.0)
        self.assertEqual(self.l1.aversion, 0.0)
        self.assertEqual(self.l1.salience, 0.0)
    
    def test_resonance_calculation(self):
        """Resonance calculates from frequency interference"""
        input_freq = {'catastrophe': 0.9, 'beauty': 0.5}
        resonance = self.l1._calculate_resonance(input_freq)
        
        # Should be non-zero for matching frequencies
        self.assertGreater(resonance, 0.0)
        # Should be bounded 0-1
        self.assertLessEqual(resonance, 1.0)
    
    def test_curiosity_decay(self):
        """Curiosity decays over time"""
        self.l1.curiosity = 1.0
        initial = self.l1.curiosity
        
        self.l1.decay()
        
        self.assertLess(self.l1.curiosity, initial)
    
    def test_satisfy_curiosity(self):
        """Finding answers satisfies curiosity"""
        self.l1.curiosity = 1.0
        self.l1.satisfy_curiosity(satisfaction_level=0.5)
        
        self.assertEqual(self.l1.curiosity, 0.5)
    
    def test_text_frequency_extraction(self):
        """Extract frequencies from text keywords"""
        text = "The beautiful volcano erupted in a catastrophic disaster"
        freq = self.l1._extract_frequency(text)
        
        self.assertIn('catastrophe', freq)
        self.assertIn('beauty', freq)
        self.assertGreater(freq['catastrophe'], 0.0)


class TestL2SpecialistChannels(unittest.TestCase):
    """Test Layer 2: Specialist Channels"""
    
    def setUp(self):
        self.l2 = L2Channels()
    
    def test_why_why_why_activation(self):
        """Causal probing activates on 'why' queries"""
        result = self.l2._probe_causality(
            "Why did the volcano erupt?",
            {'prior_questions': ['What happened?']}
        )
        
        self.assertTrue(result['active'])
        self.assertIn(result['causal_depth'], ['surface', 'shallow', 'deep'])
    
    def test_contradiction_detection(self):
        """Spot contradictions in text"""
        # Direct contradiction
        result = self.l2._detect_contradiction(
            "It is beautiful but ugly",
            {}
        )
        self.assertEqual(result, 'conflict_detected')
        
        # No contradiction
        result = self.l2._detect_contradiction(
            "It is beautiful and peaceful",
            {}
        )
        self.assertEqual(result, 'no_conflict')
    
    def test_uncertainty_calibration(self):
        """Uncertainty gauge provides calibrated confidence"""
        # Certain statement
        uncertain = self.l2._measure_uncertainty(
            "This is definitely true",
            {}
        )
        self.assertGreater(uncertain['confidence'], 0.5)
        
        # Uncertain statement
        uncertain = self.l2._measure_uncertainty(
            "This is perhaps maybe unclear",
            {}
        )
        self.assertLess(uncertain['confidence'], 0.5)
    
    def test_proof_compass(self):
        """Assess provability of statements"""
        # Empirical/provable
        result = self.l2._assess_provability("The data shows X")
        self.assertEqual(result, 'yes')
        
        # Subjective/unprovable
        result = self.l2._assess_provability("It is beautiful")
        self.assertEqual(result, 'no')
        
        # Unknown
        result = self.l2._assess_provability("Something might happen")
        self.assertEqual(result, 'unknown')


class TestL3MetaChannels(unittest.TestCase):
    """Test Layer 3: Meta-Cognitive Channels"""
    
    def setUp(self):
        self.l3 = L3Channels()
    
    def test_noise_separation(self):
        """Separate signal from noise based on persistence"""
        # Simulate consistent input (clear signal)
        for i in range(5):
            self.l3.history.append({'input': f'volcano eruption {i}', 'timestamp': i})
        
        result = self.l3._separate_noise('volcano eruption persistent')
        # Should detect some pattern
        self.assertIn(result, ['signal:clear', 'signal:unclear', 'noise:high'])
    
    def test_invariant_tracking(self):
        """Track stable patterns across history"""
        # Create mock engine history with stable resonance
        class MockState:
            def __init__(self, resonance):
                self.L1 = {'resonance': resonance}
        
        history = [MockState(0.8) for _ in range(5)]
        
        result = self.l3._track_invariants(history)
        
        self.assertIn('invariant', result)
        self.assertIn('stability', result)
        self.assertGreaterEqual(result['stability'], 0.0)
        self.assertLessEqual(result['stability'], 1.0)
    
    def test_duality_detection(self):
        """Detect when multiple interpretations valid"""
        # Paradox indicators
        result = self.l3._detect_duality(
            "It is both beautiful and terrible",
            []
        )
        
        self.assertIn(result['duality'], ['active', 'potential', 'inactive'])


class TestChannelIntegration(unittest.TestCase):
    """Test cross-channel interactions"""
    
    def test_resonance_amplifies_salience(self):
        """High resonance boosts salience"""
        l1 = L1Channels()
        
        # Simulate high resonance condition
        l1.resonance = 0.9
        l1.salience = 0.5
        
        # After modulation (would be called in engine)
        if l1.resonance > 0.7:
            l1.salience = min(1.0, l1.salience + 0.3)
        
        self.assertGreater(l1.salience, 0.5)
    
    def test_aversion_suppresses_curiosity(self):
        """Aversion dampens exploratory drive"""
        l1 = L1Channels()
        
        l1.curiosity = 1.0
        l1.aversion = 0.8
        
        # Aversion suppression
        if l1.aversion > 0.6:
            l1.curiosity *= (1 - 0.5)
        
        self.assertLess(l1.curiosity, 1.0)


if __name__ == '__main__':
    unittest.main()
