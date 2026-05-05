# Contributing to MCBSE

Thank you for your interest in contributing to the Multi-Channel Biosemiotic Engine! This document provides guidelines for contributing to the project.

## Code of Conduct

Be respectful. Be collaborative. Assume good intent.

## How to Contribute

### Reporting Bugs

If you find a bug, please open an issue with:

- A clear description of the problem
- Steps to reproduce
- Expected vs. actual behavior
- Your environment (OS, Python version, MCBSE version)
- Any relevant code snippets or error messages

### Suggesting Enhancements

Enhancement suggestions are welcome! Please open an issue with:

- A clear description of the enhancement
- Rationale for why it would be useful
- Possible implementation approaches
- Whether you're interested in implementing it

### Pull Requests

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Run tests (`pytest tests/`)
5. Commit with clear messages
6. Push to your fork
7. Open a Pull Request

#### PR Guidelines

- Follow existing code style (PEP 8)
- Add tests for new functionality
- Update documentation as needed
- Keep changes focused and atomic
- Reference relevant issues

## Development Setup

```bash
# Clone your fork
git clone https://github.com/RyanJohnLaubscher/MCBSE.git
cd MCBSE

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install in development mode
pip install -e ".[dev]"

# Run tests
pytest tests/ -v
```

## Project Structure

```
MCBSE/
├── mcbse/              # Core package
│   ├── channels/       # L1, L2, L3 channel implementations
│   ├── retrieval/      # Semantic matching systems
│   └── engine.py       # Main CognitiveEngine
├── examples/           # Usage examples
├── tests/             # Test suite
├── docs/              # Documentation
└── notebooks/         # Jupyter notebooks (demos)
```

## Areas for Contribution

### High Priority

- **New Channel Implementations**: L2/L3 specialists for specific domains
  - Clinical diagnostic channels
  - Legal reasoning channels
  - Musical analysis channels
  
- **Performance Optimization**: 
  - Faster frequency calculations
  - Caching strategies
  - Parallel processing for batch operations

- **Visualization Tools**:
  - Real-time channel state visualization
  - Interactive channel flow diagrams
  - Resonance graph plotting

### Medium Priority

- **Additional Retrieval Methods**:
  - Vector database integration (Pinecone, Weaviate)
  - Graph-based semantic networks
  - Multi-modal fusion (text + image + audio)

- **Applications**:
  - Web interface for MCBSE exploration
  - API server (FastAPI)
  - Browser-based demo

- **Documentation**:
  - Tutorial notebooks
  - Video tutorials
  - Case study writeups

### Research Contributions

We're particularly interested in:

- Empirical studies comparing MCBSE to neural approaches
- Biological validation studies (fMRI correlation)
- Safety evaluation frameworks
- Philosophical analysis of frequency-based cognition

## Channel Development Guide

To add a new L2 specialist channel:

```python
# mcbse/channels/l2_specialist.py

def _new_specialist(self, input_data: Any, context: Dict) -> Dict:
    """
    New specialist channel description
    
    Args:
        input_data: Input to analyze
        context: Prior context from emotional archaeology
        
    Returns:
        Dict with channel-specific output
    """
    # Implementation here
    return {
        'key': 'value',
        'confidence': 0.9
    }
```

Then add to the `process()` method and update documentation.

## Testing

Run the full test suite:

```bash
pytest tests/ -v --cov=mcbse --cov-report=html
```

Add tests for new channels in `test_channels.py`:

```python
def test_new_specialist(self):
    l2 = L2Channels()
    result = l2._new_specialist("test input", {})
    assert 'key' in result
```

## Documentation

Update relevant documentation:

- `docs/architecture.md` for architectural changes
- `docs/api_reference.md` for API changes
- `README.md` for user-facing changes
- Docstrings for all public methods

## Questions?

- Open a Discussion on GitHub
- Email: ryanmusic@mac.com

## Recognition

Contributors will be acknowledged in:

- README.md contributors section
- Release notes
- Academic papers (with permission)

Thank you for helping build machines that resonate!

---

*MCBSE: Invented by Ryan John Laubscher | UK Patent Pending 2604079.0*