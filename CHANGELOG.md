# Changelog

Format: [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
versioning: [SemVer](https://semver.org/spec/v2.0.0.html).

## [0.1.0] — first public release (research scaffold)

Initial public reference implementation of the MCBSE channel hierarchy
described in the paper ([Zenodo: 20037819](https://zenodo.org/records/20037819)).

### Added
- `mcbse.CognitiveEngine` — pipeline that runs input through L3 → L2 → L1
  with cross-channel modulation.
- `mcbse.channels.L1Channels` — four heuristic affect-shaped scalars
  (resonance, curiosity, aversion, salience).
- `mcbse.channels.L2Channels` — five interpretation-shaped values
  (why_why_why, emotional_archaeologist, contradiction_spotter,
  uncertainty_gauge, proof_compass), all keyword/substring heuristics.
- `mcbse.channels.L3Channels` — three pattern-shaped values
  (noise_separator, invariant_tracker, duality_detector).
- `mcbse.retrieval.SemanticBridge` — independent OpenCV ORB image matcher.
- `mcbse.config.MCBSEConfig` — typed config schema (not yet consumed by
  the engine; see `RELEASE_STATUS.md`).
- `mcbse.cli` — `mcbse process` / `report` / `demo` / `config` CLI.
- `mcbse.server` — FastAPI wrapper (requires `[server]` extra).
- `mcbse.visualization` — matplotlib plots (requires `[viz]` extra).
- 14 unit tests pinning current heuristic behaviour.
- README, RELEASE_STATUS, architecture, quickstart docs.

### Notes
- The channels are **heuristic**. "Resonance", "frequency", and
  "uncertainty gauge" in the source name scoring functions, not
  signal-processing primitives.
- `engine.retrieve()` is a placeholder returning `[]`.
- `MCBSEConfig` does not yet drive engine behaviour.
- Two illustrative-only files (`nhs_mslt_demo.py`, `therapy_assistant.py`)
  were intentionally **excluded** from the public release surface and
  moved to `archive/illustrative_only/` with non-clinical warnings.
- The `compare_transformer` benchmark was excluded from the public
  release because its transformer baseline was a hardcoded estimate, not
  a measurement.

### Patent
- UK Patent Application 2604079.0 (pending). Covers the three-layer
  channel hierarchy, resonance scoring, cross-channel modulation, the
  curiosity-driven update mechanism, and the dedicated uncertainty channel.
