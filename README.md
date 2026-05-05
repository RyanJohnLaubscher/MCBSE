# MCBSE — Reference Implementation (Research Scaffold)

[![Status: Research Scaffold](https://img.shields.io/badge/status-research%20scaffold-orange.svg)]()
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![UK Patent Pending](https://img.shields.io/badge/Patent-UK%202604079.0-red.svg)]()

A small Python reference implementation of the channel-hierarchy architecture
sketched in the paper **"MCBSE: A Multi-Channel Biosemiotic Engine for Cognitive Computation"**
([Zenodo: 20037819](https://zenodo.org/records/20037819)).

> **Read this first.** This repo is an early, deliberately small Python
> scaffold built so the architecture in the paper has a concrete, runnable
> shape that other people can read, criticise, fork, and extend. **It is not
> a finished cognitive engine, it is not the most advanced internal version
> of the architecture, and the channels here are implemented with keyword
> and heuristic logic — not signal-processing primitives.** The terms
> "resonance", "frequency", "eigenfrequency", and "uncertainty gauge" in the
> source refer to scoring functions over keyword features, not anything
> spectral. Take this code as a starting point for the paper, not as a
> claim about what MCBSE *is*.

See [`RELEASE_STATUS.md`](RELEASE_STATUS.md) for an exact, file-by-file
breakdown of what is implemented, what is heuristic, and what is a placeholder.

---

## What this repo is

- A runnable Python package (`mcbse`) that exposes the L1/L2/L3 channel
  hierarchy from the paper as an inspectable data structure.
- A test suite (14 unit tests, all green) that pins the heuristic behaviour
  of each layer so refactors don't silently change it.
- One end-to-end example (`examples/painting_curation.py`) that processes
  text through the channels and prints channel state.
- A documented surface for discussion and extension.

## What this repo is NOT

- Not a transformer replacement, not a "cognition engine", and not an AGI
  component.
- Not the most advanced implementation of the architecture in private use.
- Not a clinical, therapeutic, or diagnostic tool. Two early sketches
  (`nhs_mslt_demo.py`, `therapy_assistant.py`) that printed
  medical-shaped output from keyword logic have been **excluded from
  the public release surface** — see `RELEASE_STATUS.md`.
- Not a benchmark of MCBSE vs neural networks. There is no honest
  comparison in this repo.

---

## Install

```bash
git clone https://github.com/RyanJohnLaubscher/MCBSE.git
cd mcbse
pip install -e .
```

Verify:

```bash
python -m pytest tests/ -o addopts=""
# expected: 14 passed
```

---

## Minimal usage

```python
from mcbse import CognitiveEngine

engine = CognitiveEngine()
state = engine.process("The beautiful volcano erupted in catastrophic destruction")

# state.L1, state.L2, state.L3 are dicts of channel values
print(state.L1)
# e.g. {'resonance': 0.14, 'curiosity': 0.0, 'aversion': 0.0, 'salience': 0.07}

print(state.L2['contradiction_spotter'])
# 'no_conflict' or 'conflict_detected' — keyword-pair detection

print(state.L2['uncertainty_gauge'])
# {'confidence': 0.5, 'entropy': 0.5, ...} — heuristic from certainty-marker words
```

`engine.get_channel_report()` returns a human-readable dump of the latest
channel state. (On Windows consoles using cp1252, redirect output via UTF-8
to avoid the block characters crashing the encoder.)

---

## How the channels actually work (honest version)

| Layer | Purpose in paper | Implementation in this repo |
|---|---|---|
| L1 Core Affect | Affective primitives via constructive interference | Keyword counts mapped to a fixed table of "eigenfrequency" weights, summed and normalised |
| L2 Specialist | Causal probing, contradiction, uncertainty, provability | Keyword-pair and marker-word heuristics; uncertainty is a hand-tuned linear function of marker words |
| L3 Meta-Cognitive | Pattern extraction, invariants, dual interpretations | Set-overlap persistence, variance over recent resonance values, ambiguity-keyword presence |

If you read the source, none of this involves Fourier transforms,
oscillations, or learned parameters. The "eigenfrequencies" are
hand-chosen scalars in `L1Channels.__init__`. The "uncertainty gauge" is
calibrated against nothing. `engine.retrieve()` is a stub that returns `[]`.

This is the point of releasing it as a **research scaffold**: you can
replace each layer with something stronger and the rest of the pipeline
keeps working.

---

## Repository layout

```
mcbse/
├── mcbse/
│   ├── engine.py              # CognitiveEngine — pipeline + cross-channel modulation
│   ├── channels/
│   │   ├── l1_core.py         # 4-channel affect layer (heuristic)
│   │   ├── l2_specialist.py   # 5 specialist channels (heuristic)
│   │   └── l3_meta.py         # 3 meta-cognitive channels (heuristic)
│   ├── retrieval/
│   │   └── semantic_bridge.py # OpenCV ORB image matching (independent utility)
│   ├── visualization.py       # matplotlib plots (optional dep)
│   ├── server.py              # FastAPI wrapper (optional dep)
│   ├── cli.py                 # mcbse CLI entry point
│   └── config.py              # Config dataclasses
├── examples/
│   └── painting_curation.py   # End-to-end channel-state demo
├── tests/
│   └── test_channels.py       # 14 unit tests, all passing
├── docs/
│   └── architecture.md        # Architecture description (matches paper)
├── LICENSE                    # MIT + patent notice
├── RELEASE_STATUS.md          # File-by-file status: implemented / heuristic / placeholder
└── pyproject.toml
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

---

## License & patent

Code: MIT (see `LICENSE`).

The architecture and methods are covered by **UK Patent Application
2604079.0 (pending)**. The MIT licence applies to the source in this
repository. Patent rights are reserved by the inventor; for commercial
licensing or use beyond research and personal experimentation, contact
**ryanmusic@mac.com**.

---

## Contributing & contact

Issues and pull requests are welcome. Honest critique of the heuristics
or the architecture is welcome and useful — that is why this code is
public. Email: **ryanmusic@mac.com**.
