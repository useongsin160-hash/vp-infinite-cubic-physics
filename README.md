# VP Infinite-Cubic Physics (Pure Edition) v2.0

*English | [한국어](README.ko.md)*

> A standalone fictional physical-mathematical monograph built on the premise that virtual particles are real - formally peer-reviewed through an adversarial multi-agent Claude Code pipeline on a single Pro subscription.

- **Read the Treatise (v2.0)**: [English Edition (3,359 lines)](docs/VP-Infinite-Cubic-Physics-v2.0-EN.md) | [Korean Edition (3,359 lines)](docs/VP-Infinite-Cubic-Physics-v2.0-KO.md)
- **Translation Glossary**: [glossary-en-ko.md](docs/glossary-en-ko.md)
- **Verification Rules**: [workflow/CLAUDE.md](workflow/CLAUDE.md) | [workflow/stage3-rules.ko.md](workflow/stage3-rules.ko.md)

---

## Project Snapshot (Verified Local Telemetry)

Over **18 days** (`2026-11-13` to `2026-11-30`), this project ran a formal, adversarial peer-review audit of a 3,359-line fictional physics framework (16 chapters, Appendices A-G, 68 Lean 4 declarations) to check whether its fictional rules accidentally violate Bianchi identities, BRST cohomology (`Q_B² = 0`), Schwinger pair-production backreaction, or mean-field conservation laws.

| Metric | Recorded Value |
|---|---|
| **Claude Code Usage (Pro Plan)** | `764,502,861` total tokens (`11,029,624` output) across `3,462` API calls and `123` subagents |
| **Prompt Cache Read Ratio** | **`94.4%`** (`711.13M` cache read / `42.33M` cache write / `7,040` uncached input) |
| **Models (Claude Code)** | Claude Opus 5.5 (`2,815` calls), Claude Sonnet 5.5 (`514` calls), Claude Fable 5.2 (`133` calls) |
| **Audit Output** | `12` chapter reports, `257` confirmed findings (`4-F27` rejected by adversarial refuter), `47` design decisions (`D0`-`D46`), `7` new explicit divergence axioms (`H28`-`H34`) |
| **Final Integrity Audit (v1.9 -> v2.0)** | `334` diff hunks mapped 1:1 to `582` log rows (`0` unmapped hunks, `0` ghost applied rows, `0` em-dashes, original v1.9 SHA-256 untouched) |
| **Machine-Checked Proofs** | `68` Lean 4 theorems/lemmas/instances preserved byte-for-byte in Appendix G |

*(A separate cross-model integration, translation, and QA pass in Antigravity added `98.34M` tokens across `398` turns before English translation.)*

---

## Adversarial Verification Architecture

During an early Chapter 3 test, an 11-agent prototype consumed ~30% of the weekly Claude Pro limit. Rather than abandoning formal verification, the pipeline in [workflow/CLAUDE.md](workflow/CLAUDE.md) was redesigned around a hard cap of `<= 6` agents per chapter, role-based model tiering, and persistent disk handoffs:

```mermaid
flowchart LR
    Src["v1.9 Treatise (3,300+ lines)"] --> E
    subgraph sgWA["Workflow A (<= 4 agents): Discovery & Computation"]
        E["Extractors (Sonnet 5.5): Claim extraction & consistency"]
        R["Recalculator (Opus 5.5): Python SymPy/SciPy checks"]
        T["Reality Checker (Opus 5.5): Literature & candidate triage"]
        E --> R --> T
    end
    T --> Disk["Persistent Handoff on Disk"]
    Disk --> Ref
    subgraph sgWB["Workflow B (<= 2 agents): Adversarial Red-Team"]
        Ref["Adversarial Refuter (Opus 5.5): Disprove weak findings"]
        Rep["Final Reporter (Opus 5.5): Adjudicate & emit report"]
        Ref --> Rep
    end
    Rep --> Dec["47 Design Decisions (D0-D46) + 257 Verified Fixes"]
    Dec --> Final["v2.0 Final Audit: 334/334 Diff-to-ID Match"]
```

---

## Reproduce the Core Physics Checks (3 Seconds)

Three self-contained verification scripts used during Stage 3 integration are included under `verification/`:

```bash
pip install numpy scipy sympy
python verification/D8_mean_field_conservation.py
python verification/D9_3form_ghost_ladder.py
python verification/D20_schwinger_backreaction.py
```

- **`D8_mean_field_conservation.py`**: Simulates 16-dimensional fermionic Fock-space TDHF unitary evolution (`M = 4`, 100 steps) for correlated `N = 2` mixed states, Slater determinants, and BCS paired superpositions, verifying entropy and 2-body cumulant conservation to `< 5 × 10⁻¹⁵` against a true 2-body control (`||λ₂||_F = 1.07`).
- **`D9_3form_ghost_ladder.py`**: Symbolically verifies the general `D`-dimensional `p`-form reducible gauge-symmetry ghost ladder identity `sum_{k=0}^p (-1)^k (k+1) C(D, p-k) = C(D-2, p)` for `p = 0..5`, confirming `4 - 12 + 12 - 4 = 0` propagating degrees of freedom for 4D 3-form domain-wall charges (`H28`).
- **`D20_schwinger_backreaction.py`**: Recomputes relativistic Schwinger electric-field depletion when rest energy (`2 m_e c²`) is supplied by the VP reservoir while kinetic energy is drawn from the electric field (`62.1x` faster at `E_c`, `1.20 × 10⁶x` faster at `E_flip`).

---

## Repository Layout

```text
vp-infinite-cubic-physics/
├── README.md                              # English overview
├── README.ko.md                           # Korean overview
├── LICENSE                                # Dual license: MIT (code) + CC BY 4.0 (docs)
├── docs/
│   ├── VP-Infinite-Cubic-Physics-v2.0-EN.md
│   ├── VP-Infinite-Cubic-Physics-v2.0-KO.md
│   ├── glossary-en-ko.md
│   └── archive/
│       └── VP-Infinite-Cubic-Physics-v1.9-KO.md
├── workflow/
│   ├── CLAUDE.md                          # Adversarial multi-agent verification rules
│   ├── stage3-rules.ko.md                 # Stage 3 integration rules
│   ├── decisions-D0-D46.ko.md             # 47 formal design decisions
│   ├── apply-log.ko.md                    # 582-row line-level application log
│   └── final-qa-report.ko.md              # 334-hunk 1:1 diff-to-ID audit
├── verification/
│   ├── D8_mean_field_conservation.py / _out.txt
│   ├── D9_3form_ghost_ladder.py / _out.txt
│   └── D20_schwinger_backreaction.py / _out.txt
└── reports/
    ├── ch00_report.ko.md ... appendix_report.ko.md
    └── D23_final_v3.ko.md                 # H31 boundary-condition analysis & Menger sponge topology
```

## License

- **Documentation & Monograph** (`docs/`, `workflow/`, `reports/`, `README*.md`): [CC BY 4.0](LICENSE)
- **Verification Code** (`verification/*.py`): [MIT License](LICENSE)
