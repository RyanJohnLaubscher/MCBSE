# Quickstart

A small Python reference implementation. Five-minute tour.

> Reminder: the channels are heuristic (keyword counts, set overlap,
> hand-tuned thresholds). See `RELEASE_STATUS.md` for what is actually
> implemented vs. heuristic vs. placeholder.

---

## Install

```bash
git clone https://github.com/RyanJohnLaubscher/MCBSE.git
cd mcbse
pip install -e .
```

Optional extras (if you want the visualizer or the FastAPI wrapper):

```bash
pip install -e ".[viz]"     # matplotlib + networkx for ChannelVisualizer
pip install -e ".[server]"  # fastapi + uvicorn for mcbse.server
```

---

## 1. Initialise the engine

```python
from mcbse import CognitiveEngine

engine = CognitiveEngine()
```

## 2. Process input

```python
state = engine.process("The beautiful volcano erupted in catastrophic destruction")
```

## 3. Inspect the channels

```python
# L1: four scalar affect-shaped values, computed from keyword counts
print(state.L1)
# {'resonance': 0.144, 'curiosity': 0.0, 'aversion': 0.0, 'salience': 0.072}

# L2: five interpretation-shaped values from substring rules
print(state.L2['contradiction_spotter'])
# 'no_conflict' or 'conflict_detected'

print(state.L2['uncertainty_gauge'])
# {'confidence': 0.5, 'entropy': 0.5, 'calibrated': True}
# (the 'calibrated' flag is metadata, not a calibration result)

# L3: three pattern-shaped values from token-overlap and variance
print(state.L3['invariant_tracker'])
# {'invariant': 'insufficient_data', 'stability': 0.0}
# until enough turns accumulate
```

## 4. Channel report

```python
print(engine.get_channel_report())
```

The report uses Unicode block characters (`█`, `░`). On Windows
cp1252 consoles, route `stdout` through UTF-8 to avoid encoder errors.

---

## With prior context

```python
context = {
    'history': [
        {'input': 'Previous painting: peaceful landscape', 'timestamp': 1},
        {'input': 'Current topic: natural disasters',      'timestamp': 2},
    ]
}

state = engine.process("This painting combines both themes", context)
print(state.L2['emotional_archaeologist'])
# Looks for shared words from a fixed 5-word emotion vocabulary
# across the last 5 history entries.
```

## Batch over a list of strings

```python
statements = [
    "A peaceful morning",
    "Suddenly, chaos erupted",
    "But beauty remained",
]

for s in statements:
    state = engine.process(s)
    print(f"{s[:30]:30s}  resonance={state.L1['resonance']:.2f}")
```

---

## Independent utility: image similarity

`mcbse.retrieval.SemanticBridge` is an OpenCV ORB matcher bundled
with the package. It does NOT use the L1/L2/L3 channels — it is a
plain image-similarity helper.

```python
from mcbse.retrieval import SemanticBridge

bridge = SemanticBridge(similarity_threshold=0.85)
matches = bridge.find_matches(
    source_dir='./images_a',
    target_dir='./images_b',
)
for m in matches:
    print(f"{m.source_path} -> {m.target_path}  ({m.similarity_score:.3f})")
```

---

## Common install issues

### OpenCV

```bash
# Ubuntu/Debian
sudo apt-get install libgl1-mesa-glx libglib2.0-0
# macOS
brew install opencv
# Windows: pre-built wheels usually work
pip install opencv-python
```

---

## Citation

```bibtex
@misc{laubscher2025mcbse,
  title  = {MCBSE: A Multi-Channel Biosemiotic Engine for Cognitive Computation},
  author = {Laubscher, Ryan John},
  year   = {2025},
  doi    = {10.5281/zenodo.20037819},
  note   = {UK Patent Application 2604079.0 (pending)}
}
```

Contact: **ryanmusic@mac.com**.
