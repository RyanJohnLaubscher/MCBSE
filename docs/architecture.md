# Architecture (paper sketch)

This document describes the **architecture proposed in the paper**
([Zenodo: 20037819](https://zenodo.org/records/20037819)).

> The implementation in this repo is a **heuristic reference scaffold**
> for that architecture, not a faithful realisation of every claim below.
> See [`../RELEASE_STATUS.md`](../RELEASE_STATUS.md) for what is actually
> implemented vs heuristic vs placeholder.

---

## Channel hierarchy (paper)

The architecture proposes three layers of explicitly-named channels.
Inputs flow L3 → L2 → L1 with cross-channel modulation between them.

### L1 — Core Affect

| Channel | Range | Role in paper |
|---|---|---|
| `resonance` | 0.0–1.0 | Constructive interference with the system's "eigenfrequencies" |
| `curiosity` | 0.0–1.0 | Drive to explore; reduces when answered |
| `aversion`  | 0.0–1.0 | Repulsion signal; suppresses curiosity |
| `salience`  | 0.0–1.0 | Attention weight; amplified by resonance |

### L2 — Specialist

| Channel | Output shape | Role in paper |
|---|---|---|
| `why_why_why`            | `{causal_depth, active, chain_length}` | Recursive causal probing |
| `emotional_archaeologist`| `{complex_state, sediment, excavation_depth}` | Surfaces patterns from prior context |
| `contradiction_spotter`  | `no_conflict` / `conflict_detected` | Detects logical/conceptual conflict |
| `uncertainty_gauge`      | `{confidence, entropy, ...}` | Explicit epistemic uncertainty |
| `proof_compass`          | `yes` / `no` / `unknown` | Provability sketch |

### L3 — Meta-Cognitive

| Channel | Output shape | Role in paper |
|---|---|---|
| `noise_separator`   | `signal:clear` / `signal:unclear` / `noise:high` | Discriminates signal from fluctuation |
| `invariant_tracker` | `{invariant, stability, mean_resonance}` | Surfaces stable patterns over time |
| `duality_detector`  | `{duality, interpretations, superposition_depth}` | Holds conflicting interpretations |

---

## Processing flow (paper)

```
Input → L3 (priming) → L2 (interpretation) → L1 (resonance) → output state
```

### Cross-channel modulation rules in this repo

These are the only modulation rules the reference engine actually applies.
Thresholds are hand-chosen.

- `L1.resonance > 0.7`  →  `L1.salience += 0.3` (clamped)
- `L1.aversion  > 0.6`  →  `L1.curiosity *= 0.5`
- `L2.uncertainty.confidence < 0.3`  →  set `L2.why_why_why = {causal_depth: 'deep', active: True}`

Other modulation rules referenced in the paper (e.g. contradiction
triggering emotional archaeology) are not currently realised in code.

---

## Patent

UK Patent Application **2604079.0 (pending)** covers, broadly:

1. The three-layer channel hierarchy.
2. Resonance scoring against a system table of weights.
3. Cross-channel modulation via decay and interference.
4. A curiosity-driven update mechanism.
5. Explicit uncertainty quantification through a dedicated channel.

The MIT licence applies to the source in this repository. Patent rights
are reserved by the inventor.

---

## References

- Laubscher, R.J. (2025). *MCBSE: A Multi-Channel Biosemiotic Engine for Cognitive Computation.* Zenodo. doi:10.5281/zenodo.20037819.

The paper situates the architecture against the biosemiotic literature
(Uexküll, Peirce). That framing is in the paper; this document does not
re-litigate it.
