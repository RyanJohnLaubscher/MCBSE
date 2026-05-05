# MCBSE — Release Status (v0.1.0)

This file is the source of truth for what is real in this repository.
If the README, paper, or docstrings claim something stronger than what is
listed here, those documents are wrong.

**Release type:** research scaffold / reference implementation / early
public Python layer.
**Version:** 0.1.0 (pre-alpha).
**Tests:** 14/14 passing on Python 3.9–3.13.

---

## What this repo is

- A small, runnable Python package (`mcbse`) that exposes the L1/L2/L3
  channel hierarchy from the paper as an inspectable data structure.
- A test suite that pins the **current heuristic behaviour** of each
  layer so refactors do not silently change it.
- A built-in CLI (`mcbse process`, `mcbse demo`, `mcbse report`,
  `mcbse config`) for running the engine on individual inputs without
  writing Python.
- An independent OpenCV ORB image-matching utility
  (`mcbse.retrieval.SemanticBridge`) that is bundled because it was
  useful in the painting application that motivated the architecture,
  but it is *not* part of the channel hierarchy or the patent claim.
- One end-to-end channel-state example (`examples/painting_curation.py`).
- A typed config schema (`mcbse.config.MCBSEConfig`) for v0.2 wiring.
- Optional FastAPI wrapper (`mcbse.server`, requires `[server]` extra)
  and matplotlib visualizer (`mcbse.visualization`, requires `[viz]` extra).

## What this repo is not

- **Not a transformer replacement.** No comparison to neural baselines is
  included. The previous "speedup vs Transformer" benchmark fabricated
  the transformer side from a hardcoded estimate and has been moved out
  of the release surface.
- **Not the most advanced internal version of the architecture.** This is
  an early public scaffold for discussion and external scrutiny. More
  recent private work uses a different substrate.
- **Not a clinical, diagnostic, therapeutic, or safety tool.** Two
  illustrative-only files that printed medical- and crisis-shaped output
  from keyword logic have been moved out of the public release surface
  (see "Removed from public release" below).
- **Not a finished cognitive engine.** The channels are heuristic
  scoring functions over fixed keyword vocabularies. "Resonance",
  "frequency", and "uncertainty gauge" in the source name those scoring
  functions; they are not signal-processing primitives.
- **Not a production library.** API may change in v0.2.

---

## Implemented

These do what their docstrings say.

| File / symbol | Notes |
|---|---|
| `mcbse/__init__.py` | Re-exports `CognitiveEngine`, `L1Channels`, `L2Channels`, `L3Channels`. |
| `mcbse/engine.py` — `CognitiveEngine.__init__` | Wires L1/L2/L3 and the modulation matrix. `config` arg is reserved (see Placeholder section). |
| `mcbse/engine.py` — `CognitiveEngine.process` (pipeline) | Runs L3 → L2 → L1 → cross-channel modulation, appends to history, decays L1/L2. (The work each layer does is heuristic — see next section.) |
| `mcbse/engine.py` — `CognitiveEngine.get_channel_report` | Formats latest channel state with Unicode block bars. (cp1252 console caveat — route stdout through UTF-8 on Windows.) |
| `mcbse/engine.py` — `_temporal_decay`, `_apply_modulation` | Deterministic given the channel values and hand-chosen thresholds. |
| `mcbse/channels/l1_core.py` — `L1Channels.decay` | Subtracts the per-channel decay rate, floored at 0.0. |
| `mcbse/channels/__init__.py`, `mcbse/retrieval/__init__.py` | Package re-exports only. |
| `mcbse/retrieval/semantic_bridge.py` — `SemanticBridge` | OpenCV ORB descriptor matching + Lowe ratio test + optional histogram cross-check. Independent of the channel hierarchy. |
| `mcbse/cli.py` | `mcbse process / report / demo / config` work end-to-end. `mcbse demo` is now self-contained — does not import from `examples/`. |
| `mcbse/visualization.py` | matplotlib + networkx plots. Only available if installed via `[viz]` extra; module imports are at top level. |
| `mcbse/server.py` | FastAPI wrapper with `/process`, `/retrieve`, `/channels/report`, `/health`. `/retrieve` honestly reflects that core retrieval is a placeholder (it does its own per-item processing rather than calling `engine.retrieve`). Requires `[server]` extra. |
| `tests/test_channels.py` | 14 unit tests pin current heuristic behaviour of L1/L2/L3. All passing. |
| `examples/painting_curation.py` | End-to-end channel-state demo. Runs without external data. |

## Heuristic / prototype

These run, return sensible-looking values, and the values are repeatable
under the same input — but the underlying logic is keyword counts, set
overlap, hand-chosen thresholds, and substring rules. Nothing here is
learned, validated against a benchmark, or derived from data.

| File / symbol | What it actually does |
|---|---|
| `L1Channels._extract_frequency` | Counts a fixed list of keywords per concept (six concepts: catastrophe, beauty, contradiction, mystery, familiarity, novelty). Score = matches / list length. |
| `L1Channels._calculate_resonance` | `Σ(input_score × eigen_weight) / Σ(eigen_weights)`, where `eigen_weight` is a hand-chosen scalar in `__init__`. No spectral analysis. |
| `L1Channels.process` | Combines the above and applies three IF/THEN rules involving L2/L3 results to set curiosity / aversion / salience. |
| `L2Channels._probe_causality` | Returns `surface` / `shallow` / `deep` based on count of "why" tokens in `context['prior_questions']`. |
| `L2Channels._excavate_sediment` | Iterates last 5 entries of `context['history']`; "shared emotion" = intersection with a 5-word fixed vocabulary. |
| `L2Channels._detect_contradiction` | Four hand-coded antonym pairs + a small substring check against the previous statement. |
| `L2Channels._measure_uncertainty` | `confidence = 0.5 + 0.1·(certain_markers) − 0.15·(uncertain_markers)`, clamped. The `'calibrated': True` flag is metadata, not a calibration result. |
| `L2Channels._assess_provability` | Substring search for empirical / subjective / speculative markers. |
| `L3Channels._separate_noise` | Jaccard overlap of last-3 inputs' whitespace-split tokens, thresholded at 0.6 / 0.3. |
| `L3Channels._track_invariants` | Variance over the last 5 L1 resonance values; verbal label assigned by thresholding. |
| `L3Channels._detect_duality` | Substring search for paradox markers (`both`, `either`, `yet`, `terrible beauty`, …) plus the last-2-state contradiction check. |
| `examples/painting_curation.py` | End-to-end "matching" of four queries to four paintings via the heuristic resonance score. Honest in its closing line ("matching here is a heuristic over fixed keyword tables, not a semantic model"). |
| `tests/test_channels.py` | Pins current heuristic behaviour; assertions tolerate the heuristic outputs (e.g. `causal_depth in ['surface', 'shallow', 'deep']`). |

## Placeholder / incomplete

Stubs, dead methods, and items the docs reference but the code does not deliver.

| File / symbol | Status |
|---|---|
| `mcbse/engine.py` — `CognitiveEngine.retrieve(query, min_resonance)` | Returns `[]`. There is no resonance-based retrieval implementation in v0.1. The docstring says so explicitly. |
| `mcbse/engine.py` — `config` arg | Stored on `self.config` but **not consumed** by any channel or modulation step. Documented as such in the constructor and in `mcbse/config.py`. |
| `mcbse/config.py` — `MCBSEConfig` | Typed schema with sensible defaults. **The engine does not read from it in v0.1.** Documented in module docstring. Wiring is a v0.2 task. |
| `mcbse/channels/l1_core.py` — `L1Channels.satisfy_curiosity()` | Method is correct in isolation but **never called by the engine pipeline**. The "curiosity-driven learning" mechanism described in the paper is not realised in this code. |

---

## Removed from public release

These were on disk in earlier drafts. They have been moved into
`archive/` (still on disk for the inventor's own reference, **not part
of the v0.1 public release surface**).

| Path now | Why it's not public |
|---|---|
| `archive/benchmarks_unreleased/compare_transformer.py` | "Speedup vs Transformer" was computed against a hardcoded `0.01s` estimate, not a measurement. Memory comparison divided 110MB BERT by a 64-byte channel struct. Single biggest credibility kill in the original repo. |
| `archive/illustrative_only/nhs_mslt_demo.py` | Printed strings shaped like clinical diagnostic impressions (`"DIAGNOSTIC IMPRESSION: High likelihood of narcolepsy type 1 or 2"`) from keyword logic over a few thresholds. Now carries an explicit non-clinical warning block at the top of the file. |
| `archive/illustrative_only/therapy_assistant.py` | Flagged `CRISIS_LANGUAGE` for suicide-risk assessment from substring matching against four phrases. Now carries an explicit non-clinical warning block at the top of the file. |
| `archive/deploy_unreleased/kubernetes/`, `terraform/`, `docker-compose.yml` | Aspirational deploy scaffolding for an alpha library; not exercised, not load-bearing. Reads as LLM-generated padding. |
| `archive/docs_unreleased/faq.md` | Contained an "agent personas" section ("Tim / Pure / Spring / Kimi") and references to a "bulletin board system" with no code behind any of it. |
| `archive/docs_unreleased/api_reference.md` | Documented `mcbse.exceptions` and `mcbse.types` modules that do not exist; quickstart-style examples called methods that are placeholders. |
| `archive/ci_unreleased/docs.yml` | Workflow ran `mkdocs build`, but there is no `mkdocs.yml` in the repo. Re-enable when docs are real. |

---

## Credibility traps fixed before v0.1

Every item on this list was a real defect in the original codebase. Each
one was the kind of thing a skeptical reader would find within minutes.

1. **Every `.py` file was malformed.** All 19 source files were saved with literal `\n` and `\"` escape sequences instead of real newlines/quotes — none parsed as Python. Fixed with a deterministic unescape pass; tests now run.
2. **Every `.md` doc had the same defect.** `architecture.md`, `quickstart.md`, `api_reference.md`, `faq.md`, `CHANGELOG.md` rendered as one giant blob of `\n` text. Fixed by the same pass; the docs that survived to release were then rewritten honestly; the rest were archived.
3. **Quick-start example used a wrong API.** Old README's `result.channels['L1']` would have thrown `AttributeError` on first paste — the actual API is `state.L1`. Replaced.
4. **`engine.retrieve()` was documented as a working semantic retrieval API but returned `[]`.** Now explicitly marked as a placeholder in its docstring and in this file.
5. **`compare_transformer.py` reported a fake speedup.** The "transformer time" was a hardcoded `0.01s × n_iterations`. The memory comparison divided full BERT against one channel struct. Moved out of the public release.
6. **Two example files printed clinical/therapy-shaped output from keyword rules.** `nhs_mslt_demo.py` and `therapy_assistant.py`. Moved out of the public release with explicit warning blocks.
7. **Docs referenced modules that did not exist** (`mcbse.exceptions`, `mcbse.types`). Those docs were archived.
8. **Docs referenced internal "agent personas"** (Tim, Pure, Spring, Kimi) and a "bulletin board system" with no code behind them. Cut.
9. **`mcbse demo` CLI subcommand imported from `examples/`**, which is excluded from the installable package — `mcbse demo` would have failed on a clean install. Rewritten to be self-contained.
10. **`mcbse.visualization` and `mcbse.server` imported `matplotlib` / `fastapi` / `uvicorn` at top level**, but those packages were not in `install_requires`. A clean `pip install` then `import mcbse.visualization` would have raised `ModuleNotFoundError`. Now declared as `[viz]` and `[server]` extras and documented as such.
11. **`mcbse-demo` console-script entry point referenced the excluded `examples/` package.** Removed; replaced with `mcbse` (CLI) and `mcbse-server` (requires `[server]` extra).
12. **`pyproject.toml` declared `audio` / `ml` / `docs` extras** with dependencies (`openai-whisper`, `torch`, `transformers`, `mkdocs`) for code that does not exist in the public release. Removed.
13. **`pandas` and `typing-extensions` were declared as core dependencies** but neither is imported anywhere in the released code. Removed.
14. **`engine.process` used `np.datetime64('now').astype(float)`** which is deprecated in modern NumPy. Replaced with `time.time()`.
15. **`docs.yml` workflow** ran `mkdocs build` but there was no `mkdocs.yml`. Workflow archived; CI will not turn red on first push.
16. **Marketing taglines (`"Machines that resonate, not just calculate"`) and unsupported claims** ("frequency-based cognition", "biological plausibility mirrors neural oscillations", "calibrated uncertainty") were stripped from the README, docstrings, and architecture doc. The honest framing — heuristic reference scaffold for the architecture in the paper — is now consistent across README, RELEASE_STATUS, CHANGELOG, and module docstrings.

---

## What an honest v0.1 release looks like

Run on a clean clone:

```bash
git clone https://github.com/RyanJohnLaubscher/MCBSE.git
cd MCBSE
pip install -e .
python -m pytest tests/                     # 14 passed
python -c "from mcbse import CognitiveEngine; \
           print(CognitiveEngine().process('beautiful disaster').L1)"
mcbse demo                                  # self-contained demo
```

If those four commands all succeed without surprises, this release is
defensible.
