"""
MCBSE configuration dataclasses (typed container).

NOTE — v0.1 (research scaffold): MCBSEConfig is provided as a typed
configuration container with sensible defaults, but the
``CognitiveEngine`` pipeline does NOT currently read from it.
Eigenfrequencies, decay rates, and modulation weights are hard-coded
in ``mcbse.channels.l1_core`` and ``mcbse.engine``. Wiring this config
through the channels is one of the obvious extension points for v0.2.
Until then, treat this module as a schema sketch, not a control surface.
"""

import json
import yaml
from pathlib import Path
from typing import Dict, Any, Optional
from dataclasses import dataclass, asdict


@dataclass
class DecayConfig:
    """Channel decay rates"""
    curiosity: float = 0.15
    resonance: float = 0.05
    aversion: float = 0.08
    salience: float = 0.10


@dataclass
class ModulationConfig:
    """Cross-channel modulation weights"""
    resonance_amplifies_salience: float = 0.3
    aversion_suppresses_curiosity: float = 0.5
    curiosity_drives_exploration: float = 0.4
    high_uncertainty_boosts_why_why_why: float = 0.3
    contradiction_triggers_emotional_archaeology: float = 0.4


@dataclass
class MCBSEConfig:
    """Complete MCBSE configuration"""
    
    # Eigenfrequencies (system natural resonances)
    eigenfrequencies: Dict[str, float] = None
    
    # Decay configuration
    decay: DecayConfig = None
    
    # Modulation configuration
    modulation: ModulationConfig = None
    
    # Channel thresholds
    resonance_threshold: float = 0.6
    curiosity_threshold: float = 0.7
    aversion_threshold: float = 0.6
    
    # History settings
    history_length: int = 100
    
    # Retrieval settings
    default_min_resonance: float = 0.5
    
    def __post_init__(self):
        """Set defaults if not provided"""
        if self.eigenfrequencies is None:
            self.eigenfrequencies = {
                'catastrophe': 0.9,
                'beauty': 0.85,
                'contradiction': 0.8,
                'mystery': 0.75,
                'novelty': 0.7,
                'familiarity': 0.6,
                'violence': 0.88,
                'peace': 0.82,
                'chaos': 0.85,
                'order': 0.65
            }
        
        if self.decay is None:
            self.decay = DecayConfig()
        
        if self.modulation is None:
            self.modulation = ModulationConfig()
    
    @classmethod
    def from_file(cls, path: str) -> 'MCBSEConfig':
        """Load configuration from file (JSON or YAML)"""
        path = Path(path)
        
        if not path.exists():
            raise FileNotFoundError(f"Config file not found: {path}")
        
        with open(path, 'r') as f:
            if path.suffix in ['.yaml', '.yml']:
                data = yaml.safe_load(f)
            else:
                data = json.load(f)
        
        return cls.from_dict(data)
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'MCBSEConfig':
        """Create config from dictionary"""
        # Handle nested dataclasses
        if 'decay' in data:
            data['decay'] = DecayConfig(**data['decay'])
        if 'modulation' in data:
            data['modulation'] = ModulationConfig(**data['modulation'])
        
        return cls(**data)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert config to dictionary"""
        result = asdict(self)
        return result
    
    def save(self, path: str, format: str = 'json'):
        """Save configuration to file"""
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        
        data = self.to_dict()
        
        with open(path, 'w') as f:
            if format == 'yaml':
                yaml.dump(data, f, default_flow_style=False)
            else:
                json.dump(data, f, indent=2)
    
    def validate(self) -> bool:
        """Validate configuration values"""
        # Check eigenfrequencies are in valid range
        for name, value in self.eigenfrequencies.items():
            if not 0.0 <= value <= 1.0:
                raise ValueError(f"Eigenfrequency '{name}' must be 0-1: {value}")
        
        # Check decay rates
        for field in ['curiosity', 'resonance', 'aversion', 'salience']:
            value = getattr(self.decay, field)
            if not 0.0 <= value <= 1.0:
                raise ValueError(f"Decay rate '{field}' must be 0-1: {value}")
        
        return True
    
    def get_eigenfrequency(self, name: str) -> float:
        """Get eigenfrequency by name"""
        return self.eigenfrequencies.get(name, 0.5)
    
    def set_eigenfrequency(self, name: str, value: float):
        """Set eigenfrequency value"""
        if not 0.0 <= value <= 1.0:
            raise ValueError(f"Eigenfrequency must be 0-1: {value}")
        self.eigenfrequencies[name] = value


# Default configuration instance
DEFAULT_CONFIG = MCBSEConfig()


def load_config(path: Optional[str] = None) -> MCBSEConfig:
    """Load configuration, falling back to defaults"""
    if path and Path(path).exists():
        return MCBSEConfig.from_file(path)
    
    # Check for config in standard locations
    config_paths = [
        Path.home() / '.mcbse' / 'config.json',
        Path.home() / '.mcbse' / 'config.yaml',
        Path.cwd() / 'mcbse_config.json',
        Path.cwd() / 'mcbse_config.yaml'
    ]
    
    for config_path in config_paths:
        if config_path.exists():
            return MCBSEConfig.from_file(str(config_path))
    
    # Return default config
    return DEFAULT_CONFIG
