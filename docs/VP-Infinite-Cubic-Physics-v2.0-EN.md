# VP Infinite-Cubic Physics (Pure Edition)

> A standalone document of a fictional physical-mathematical system built on the premise that virtual particles are real.
> All characters and work-specific lore have been stripped away, leaving only the system itself.
> Version 2.0 · 2026-11-30 · Remaining design open questions: none

---

## 0. Document Conventions

### 0.1 Evidence Tags

| Tag | Meaning |
|---|---|
| **[Reality]** | An equation, theorem, fact, or method existing in real physics or mathematics, imported without altering its form |
| **[Reality Estimate]** | An estimate obtained by inserting actual measured values into formulas of real theories |
| **[Reality-Inspired]** | Structure borrowed from a real concept and extended in VP fashion |
| **[VP Definition]** | A rule newly defined within this system |
| **[VP Interpretation]** | Adoption of a numerical or structural coincidence as a principle of the system |
| **[VP Extension]** | Retaining the structure of a real theory while broadening its scope of application in VP fashion |
| **[Reality Calculation]** | A value directly computed from real formulas and measured values, including approximations |
| **[Derivation]** | A consequence derived by calculation from equations in this document, without introducing new assumptions |
| **[Reality: Lean-Verified]** | A mathematical proposition mechanically verified with the Lean proof assistant (Appendix G); excludes physical correspondence |

Combining tags with + or a comma means each part of the statement follows the definition of its respective tag; text after a colon gives the source or input condition for that tag, and an Assumption H number identifies the assumption in Appendix D on which the statement relies. A "new assumption" under [Derivation] means an assumption not listed in Appendix D.

All assumptions on which the system relies are listed in Appendix D.

### 0.2 Notation

- Units: natural units (setting ħ = c = 1 to write equations compactly). SI units are used only where explicit numerical values are computed. Dimensional checks are given in Appendix B.
- Spacetime indices: μ, ν, ρ, λ, α (4 components: 1 time + 3 space). The metric signature (sign convention assigned to time and space) is (+,−,−,−). (μ and λ are also used for the Higgs potential constants, distinguished by context.)
- Curvature convention: identical to Landau-Lifshitz. The Riemann curvature is R^α_{ρμν} = ∂_μΓ^α_{νρ} − ∂_νΓ^α_{μρ} + Γ^α_{μλ}Γ^λ_{νρ} − Γ^α_{νλ}Γ^λ_{μρ}, and with the first index lowered, R_{λρμν} = g_{λα}R^α_{ρμν}. The Ricci curvature is the contraction of the first and third indices, R_{ρν} = R^α_{ραν}, and the scalar curvature is R = g^{ρν}R_{ρν}. In this convention, the gravitational action is −∫√−g R/(2κ) (where κ = 8πG), and the Einstein equation is G_μν = κT_μν.
- Switches: σ_on, σ_off, σ_H, σ_g. 0 means off, 1 means on. A refined-layer designator also uses non-negative intermediate values (12.1).
- Inclusion of the thermodynamic dimension: δ_S ∈ {0, 1} (9.3).
- Weyl specification: w_s ∈ {0, 1} (1-a). Emptying: b_s ∈ {0, 1} (6-n). Both are applied by a designator via enforcement authority (7-4).
- **Designator**: an agent that designates a domain. General designators are written s, t. t is also used for time.
- **Prime Designator** 𝔄: the designator that fixed the VP constants. **Higher Designator** 𝔅: the designator that conceived the Prime Designator itself.
- **Base space**: the domain of the Prime Designator. The space in which real physics holds (Theorem 8).
- Planck length ℓ_P ≈ 1.616 × 10⁻³⁵ m: the fundamental length unit of VP (7-2). The Planck time t_P = ℓ_P/c ≈ 5.39 × 10⁻⁴⁴ s is the temporal cell of the refined-layer spacetime lattice (A2, 7-2).
- Layers: primitive layer (UV) and refined layer (IR). 6-o.
- Complete list of symbols: Appendix A.

### 0.3 At a Glance

Viewing a single domain as a **game map**:

| Division | Game Analogy | One-Line Summary |
|---|---|---|
| ① | Canvas | The floor on which space exists; without it, there is no notion of "space." Also decides whether to lay down the thermodynamic dimension |
| ② | Two light switches | Separately toggles real light / force-carrying virtual photons |
| ③ | Weight switch | Masses of elementary particles |
| ④ | Glue switch | The force binding atomic nuclei, about 99% of matter's weight |
| ⑤ | Crafting tool | Creation using materials and laws inside the map |
| ⑥ | Fuse | Cuts off infinite energy to keep it finite and protect the map. Irreversible flow (entropy increase) also arises here |
| ⑦ | Developer's mind | Decides how large and sharp a map to open |

### 0.4 Methodology of the System

> **What real physics uses only as a calculational tool, VP physics promotes to physical reality.**

| Calculational Tool in Reality | Physical Reality in VP | Axiom |
|---|---|---|
| Virtual particles (internal lines of Feynman diagrams) | Real particles filling the vacuum | A1 |
| Spacetime lattice (computational cells of lattice QCD) | Actual structure of the vacuum | A2 |
| Non-integer dimension (4 − ε dimensional calculation) | Actual dimension where thermodynamics operates | A5 |
| Compactified Euclidean time (finite-temperature calculation) | Actual direction in which heat resides | A5 |

These are tools familiar to any real-world physicist, in a world where all of them literally exist.

### 0.5 Scope

What VP describes are space, domains, and the designators that designate and manipulate domains. Devices built by science and technology are also treated within VP. Supernatural abilities that do not manipulate space, or phenomena unexplained by science, are not explained by VP and are defined separately as distinct phenomena outside VP. This document includes no equations or interpretations describing such phenomena.

---

## 1. Axioms

**Axiom A1 (Reality of Virtual Particles)** [VP Definition]
Virtual particles (particles that appear only in intermediate calculations in real physics and are not directly observed) are real. The vacuum is not empty; it is filled with virtual particles. A designator can clear the VP inside a domain down to zero via clearing (6-n) (Assumption H10). Even then, ghosts remain (Assumption H29).

Note [Reality]: Even in real-world physics, interpretation of this issue is divided. One view takes the Casimir effect as "evidence that zero-point energy is real," while the other argues that "since it can be computed from forces between charges, it is not evidence" (Jaffe, 2005). VP physics is a system that adopts the former as an axiom.

**Axiom A2 (Local Cubic Spacetime Lattice)** [VP Definition, Reality-Inspired]
The VP vacuum is a **spacetime lattice** of spacing a. All three spatial directions and the one temporal direction are sliced at the same spacing (in natural units the temporal spacing is also a; in SI units, a/c). Each cell is a 4-dimensional hypercube (a cube extended once more along the time direction) in the **local inertial frame** at that point (a reference frame feeling no gravity at that point), and a constant-time slice is a cubic lattice stacked with cubic cells. Spacetime curvature resides not in the cells themselves, but in **how cells are joined to one another**. The number of spatial cells at a single instant grows as the cube of the length ratio (cubic), and sending the spacing a to 0 makes the cell count unbounded (infinite). Because a rigid lattice cannot be laid over curved spacetime, the lattice bends along with spacetime, and calculations are performed with Regge calculus (6-l).

Lattice calculations are performed in Euclidean spacetime obtained by multiplying the time coordinate by the imaginary unit (Wick rotation, a technique that converts time and space to share the same sign), and the results are analytically continued back to real time. This is the standard method used in lattice QCD [Reality].

**Axiom A3 (Randomness of Constants)** [VP Definition, Reality-Inspired]
The constants of each division (coupling strengths, masses, tension, etc.) are algorithmically random reals (numbers that cannot be compressed, in that the shortest rule producing their first n digits has length around n digits). This randomness dissolves only for the Prime Designator who fixed those constants. To the Prime Designator, the constants are computable (7-7).

**Axiom A4 (Distinction Between Observation and Cognition)** [VP Definition]
- **Observation**: measuring a state **from inside** a domain. Handled by ⑥.
- **Cognition**: designating and holding the domain itself **from outside** the domain. Handled by ⑦.

The object of observation is a **state**; the object of cognition is a **domain**.

**Axiom A5 (Thermodynamic Dimension)** [VP Definition]
Entropy and temperature, that is, thermodynamics, operate in a separate dimension d_S lying **between** 3 and 4 dimensions.

$$
d_S=4-\varepsilon,\qquad 0<\varepsilon<1
$$

### 1.1 The Name States the Axioms Directly

| Part | Meaning | Corresponding Equations |
|---|---|---|
| VP | Virtual Particle | Axiom A1 |
| Infinite (*Muryang*, 무량, 無量) | Immeasurable / uncountable | Divergence of the cell count as lattice spacing goes to 0 (6-a), domain of the Prime Designator (7-7), load of the Prime Designator (7-11, 7-13) |
| Cubic (*Ipbang*, 입방, 立方) | Cubed / cube | Number of spatial cells at one instant (L/a)³ (6-a); in a 3D domain at sufficiently large comprehension (in the approximate form), 8× = 2³ cells per 1 bit of comprehension (7-3). In general dimension D it is 2^D×, and "cubic" refers to the shape of a constant-time slice of the spacetime lattice (cubic cells) |

### 1.2 Numerical Coincidences [Derivation + Reality + VP Interpretation]

We record numerical coincidences that are not used as rules.

**Seven Bits** [Derivation + VP Definition]

A domain configuration consists of seven yes/no choices: four switches (σ_on, σ_off, σ_H, σ_g) and three design items (δ_S, w, b) (Chapter 12). Both w and b are written inverted so that "present = 1" (whether Weyl is free, whether VP is present).

$$
\text{Config ID}=64\,\sigma_{\text{on}}+32\,\sigma_{\text{off}}+16\,\sigma_H+8\,\sigma_g+4\,\delta_S+2\,(1-w)+(1-b)
$$

- There are 2⁷ = 128 configurations. **The base space is ID 127 (all present), and the emptied-domain default is ID 0 (all absent).** The two are opposite in all seven bits.
- The number of configuration bits, 7, equals the number of divisions, 7.
- Configurations using intermediate values (12.1) are not assigned an ID.

**The Ladder** [Reality + VP Interpretation]

The Catalan-Mersenne numbers form a sequence starting from 2 and repeating "raise 2 to that power and subtract 1." The first five terms are all prime.

| Term | Value | In VP |
|---|---|---|
| c₀ | 2 | Number of states of one bit |
| c₁ | 2² − 1 = 3 | Spatial dimension; scaling factor of the Menger sponge |
| c₂ | 2³ − 1 = 7 | Number of divisions; number of configuration bits; cells discarded by the Menger sponge |
| c₃ | 2⁷ − 1 = 127 | Config ID of the base space; number of non-base-space configurations |
| c₄ | 2¹²⁷ − 1 ≈ 1.7 × 10³⁸ | Radius, in Planck lengths, of a domain opened with 127 bits of comprehension of ① (n₁ = 127) (7-2); about **2.75 km** |
| c₅ | 2^(c₄) − 1 | Roughly 5 × 10³⁷ digits; whether it is prime is unknown |

- Lucas proved in 1876 that 2¹²⁷ − 1 is prime. The next term is too large to test by any known method.
- From (7-2) and δ₁ = 2^(−n₁) in 10.1, we have R_s = ℓ_P(2^(n₁) − 1). When n₁ is an integer, the domain radius is a Mersenne number times the Planck length. Among domains with prime radius in Planck lengths, only twelve fit inside the observable universe, corresponding to n₁ = 2, 3, 5, 7, 13, 17, 19, 31, 61, 89, 107, 127, the largest being 2.75 km. The next one (n₁ = 521) is about 10¹²² m, roughly 10⁹⁵ times larger than the observable universe [Derivation].

**One Cell Left Over** [Derivation]

- The remainder of 2ⁿ − 1 upon division by 3 is 0 when n is even and 1 when n is odd.
- The Menger sponge is a space built from 3 × 3 × 3 blocks. For a domain whose comprehension of ① is an odd number of bits, covering its radius (2^(n₁) − 1 cells, by the counting of 7-3) with such blocks leaves exactly one cell over.
- The cancellation error η_s in (7-9) is of order ℓ_cut, i.e., one cell. This can be read as the one-cell mismatch between the ternary structure of the primitive layer and the binary structure of the refined layer [VP Interpretation].

**4 + 3** [Reality + VP Interpretation]

- The seven bits split into four switches and three design items. The Hamming(7,4) code, a perfect single-error-correcting code of length 7, consists of 4 data bits and 3 parity bits, has 16 codewords (matching the number of switch combinations in Chapter 12), and includes both 0000000 and 1111111 as codewords.
- Not used as a rule; merely recorded.

---

## 2. System Structure

### 2.1 Divisions and Equations

| Division | Equation | Position | Role | Mediator |
|---|---|---|---|---|
| ① Higher-Rank Tensor and Energy-Momentum | **Superior Tensor Tachyon Equation** | Condition 1 | Floor on which space stands; inclusion and value of the thermodynamic dimension | Tachyon |
| ② Virtual Photon Interference Theory | **Exterior Gauge Photon Equation** | Composition 1 | Light and electromagnetism (2 switches) | Photon |
| ③ Boson Mass-Endowment Formula | **Posterior Scalar Boson Equation** | Composition 2 | Mass (switch) | Higgs, W/Z |
| ④ Gluon Confinement Algebra | **Interior Matrix Gluon Equation** | Composition 3 | Binding (switch) | Gluon |
| ⑤ Pair-Production Integral | **Anterior Spinor Positron Equation** | Operation | Generation and creation | Electron-positron pair |
| ⑥ Non-Observation Conservation Theorem | **Ulterior Flow Ghost Equation** | Condition 2 | Infinity cutoff, maintenance, observation criterion, irreversibility | Ghost |
| ⑦ Idea of Cognition | (Outside naming rule) | Meta-condition | Designation and maintenance of the domain itself | None |

Conditions are the divisions required for space to stand (①, ⑥); composition divisions make up the contents inside a domain (②, ③, ④); operation is the division that creates from those materials (⑤); and the meta-condition is the division that determines the domain itself (⑦).

### 2.2 Naming Rule

[Adjective] + [Mathematical Object] + [Particle] + Equation. Every adjective is a Latin comparative (-ior, "more ... than").

| Adjective | Meaning | Why This Division |
|---|---|---|
| Superior | Higher / above | The floor on which everything rests, and it uses a rank-4 tensor |
| Exterior | Outer | The exterior derivative used to write Maxwell's equations |
| Posterior | Coming after | Mass arises "after" symmetry breaking (3-a) |
| Interior | Inner | Confines quarks forever inside (4-2) |
| Anterior | Coming before | Creation precedes existence |
| Ulterior | Beyond, hidden | Deals with what lies beyond observation (6-h) |

A comparative requires a **reference point** ("more than what"). That reference point is ⑦, which is why only ⑦ lies outside this rule. The phonetic overlap between "Anterior" and antiparticle (anti-) is coincidental (ante is Latin, anti is Greek).

### 2.3 Connection Structure

```mermaid
graph TD
  I7["⑦ Idea of Cognition"] -->|"domain Ω, resolution a"| C1["① Superior"]
  I7 -->|"domain Ω, resolution a"| C6["⑥ Ulterior"]
  C6 -->|"tension τ_Ω"| C1
  C1 -->|"tachyon inheritance"| P3["③ Posterior"]
  C6 -->|"flow β"| P4["④ Interior"]
  C6 -->|"irreversibility"| TH["Thermodynamics"]
  C1 -->|"thermodynamic dimension d_S"| TH
  P2["② Exterior"] -->|"charge conservation"| O5["⑤ Anterior"]
  P3 -->|"mass threshold"| O5
  P4 -->|"color neutrality, string breaking"| O5
  C6 -->|"VP energy"| O5
```

| Connection | What Passes Across | Equations |
|---|---|---|
| ⑦ → All | Domain Ω, lattice spacing a, switch authority | 7-1 to 7-4 |
| ⑥ → ① | Domain tension τ_Ω (finite residual after cutting off infinity, recorded in the ledger) | 6-e, 3.2 |
| ① → ③ | Inheritance of tachyon structure (the Higgs is a small tachyon) | 3-a |
| ③ → ⑥ | Mass alters the vacuum-energy residual | 6-k |
| ⑥ → ④ | Flow β produces asymptotic freedom and sets the confinement scale Λ_QCD | 4-a, 4-b |
| ⑥ → Thermodynamics | Irreversibility of the flow (root of entropy increase) | 6-m |
| ① → Thermodynamics | Inclusion δ_S and value ε of the thermodynamic dimension | 9.3 (S-1, S-3) |
| ② → ⑤ | Charge conservation | 2-a |
| ③ → ⑤ | Production threshold (mass) | 5-1, 5-c |
| ④ → ⑤ | Color neutrality, string breaking | 4-c, 4-d |
| ⑥ → ⑤ | VP energy supply, vacuum persistence probability | 6-1, 5-d |
| ③ ↔ ④ | Share the nucleon mass | 3-f |
| ④ ↔ ⑥ | Observability conditions take the same form | 4-c, 6-3 |
| ② ↔ ⑥ | Jointly eliminate unphysical photon components | 2-b, 6-f |
| A2 ↔ ⑤ | Lattice fermions are placed with a doubler-free operator (overlap operator) obeying the Ginsparg-Wilson relation, so no doubling occurs (Assumption H17) | 5-h |
| Ledger ↔ ① | Separation between curvature-sourcing energy and ledger-recorded energy | 3.2 |
| ⑤ → ① | Pair production prevents the tachyon hilltop from flipping | 1-3, 5-2 |

---

## 3. Master Equation

$$
\mathcal{S}_\Omega=\underbrace{-\int_\Omega d^4x\sqrt{-g}\,\frac{R}{2\kappa}}_{\text{(1) Gravity [Reality]}}\;\underbrace{-\frac{1}{48}\int_\Omega d^4x\sqrt{-g}\,F_{\mu\nu\rho\sigma}F^{\mu\nu\rho\sigma}}_{\text{(1) 3-form [Reality]}}\;+\underbrace{\frac{q_\Omega}{6}\int_{W} d^3\xi\,\epsilon^{abc}\,\partial_aX^\nu\partial_bX^\rho\partial_cX^\sigma A_{\nu\rho\sigma}}_{\text{(1) Wall charge [VP Interpretation, Assumption H28]}}\;\underbrace{-\int_\Omega d^4x\,\mathcal{V}\sqrt{-\det\!\big(g_{\mu\nu}-\partial_\mu\tilde\phi_T\,\partial_\nu\tilde\phi_T\big)}}_{\text{(1) Sen tachyon action [Reality]}}\;+\underbrace{\int_\Omega d^4x\sqrt{-g}\,\Theta_\Omega\,\mathcal{L}_{\text{SM}}\big(q;\sigma_g g_s;\sigma_H v\big)}_{\text{(2)}\sim\text{(5) [VP Extension, Assumption H3]}}\;+\underbrace{\int_\Omega d^4x\sqrt{-g}\,\mathcal{L}_{\text{gh}}}_{\text{(6) Gauge fixing and ghosts [Reality] (for }\Theta_\Omega>0\text{)}}
$$

$$
\Theta_\Omega\equiv\frac{\mathcal{V}(\phi_T)}{\tau_\Omega}\in[0,1]
$$

Here Θ_Ω ∈ [0, 1] holds when φ_T lies between the hilltop and the bottom (−τ_Ω ≤ V(φ_T) ≤ 0, 1-4). Calculations are cut off at the lattice spacing a_Ω, and ⑥ bounds the result to be finite.

| Symbol | Meaning |
|---|---|
| 𝒮_Ω | Action (the scorecard that determines which path nature actually selects) |
| Ω | **Domain.** The integration region, i.e., "how far the calculation extends." Determined by ⑦ |
| √−g, R | ①: Floor of space. √−g is the volume factor from the determinant of the metric g_μν, and R is the scalar curvature |
| A_νρσ, F_μνρσ, 𝔈 | ①: 3-form gauge field, its field strength, and the magnitude of its field strength. Belonging to the gravitational sector, it sits outside Θ and continues across walls |
| q_Ω, W | Wall charge and wall worldvolume. W is the cell face on which the tachyon kink lies (not a new variable). The designator chooses q_Ω |
| φ̃_T, φ_T | Tachyon field. φ̃_T is the field in the Sen tachyon action term, with dimension of length (in string-length units). φ_T is the canonical field rescaled so that the kinetic term takes standard form; every equation except the Sen action and those derived directly from it ((1-f), (1-g), (1-i)) is written in terms of φ_T. Near the hilltop, φ_T ≈ √τ_Ω φ̃_T |
| 𝒱(φ_T) | Tension function. Equals τ_Ω when the tachyon is at the hilltop (φ_T = 0), and 0 when it reaches the bottom. The same height has the same value whether written in terms of φ_T or φ̃_T |
| Θ_Ω | **Support factor.** An "existence permit" multiplying all contents. When it is 0, nothing can exist (1-e) |
| 𝓛_SM | Lagrangian of the Standard Model (the expression summarizing the properties of the system) |
| q; σ_g g_s; σ_H v | Slots where switches act: electric charge (②, via propagator prescription), strong coupling (④), and Higgs vacuum expectation value (③) |
| 𝓛_gh | ⑥: Gauge-fixing and ghost terms (for all gauge symmetries, including gravity and the 3-form). Wherever Θ_Ω > 0, placing it inside or outside Θ differs only by a BRST-exact term, leaving physical observables unchanged, so it is written outside. The Θ_Ω → 0 limit is left undecided |

**Definition of the 3-form and wall-charge terms** [Reality, VP Interpretation, Assumption H28]: F_μνρσ = 4∂_[μA_νρσ], and the field strength 𝔈 is defined by F_μνρσ = 𝔈√−g ε_μνρσ. In this normalization, the energy-momentum tensor of the 3-form is ½𝔈² g_μν (energy density +½𝔈², pressure −½𝔈²). W is the cell face on which the tachyon kink lies (not a new variable), and X^μ(ξ) is its embedding position. The wall is oriented by its outward normal, and the sign of q_Ω is fixed so that 𝔈_in = 𝔈_out − q_Ω in this orientation. Because wall tension comes from the Sen tachyon action term (the tachyon kink), no separate brane-tension term is included; adding one would double-count the same tension.

**Basis of the Sen tachyon action term** [Reality]: The effective tachyon action proposed by Sen has the tension function **multiplying** the entire action on the brane. As the tachyon rolls so that 𝒱 → 0, all fields on the brane (open-string excitations) vanish (Sen's conjecture), and the energy remains as tachyon matter (1-g). The VP extension broadens this multiplicative structure to the entire Standard Model (the Θ_Ω𝓛_SM term, Assumption H3). The switches in the photon sector enter through the propagator prescriptions (2-2), (2-c), and (2-c′).

**Commentary on the gauge-fixing and ghost term** [Reality]: 𝓛_gh is the combined gauge-fixing and ghost part in a covariant gauge (not an R_ξ gauge), of the form sΨ under the BRST transformation s (where Ψ is a covariant scalar density). The coupling entering s is the switched value (σ_g g_s), just as in Θ_Ω𝓛_SM. Because φ_T is a gauge singlet (ordinary derivatives in the Sen tachyon action term), s Θ_Ω = 0. Wherever Θ_Ω > 0, placing this term inside or outside Θ_Ω amounts only to a different choice of Ψ, so physical observables are identical. Equations (6-f) and (6-g) are statements for Θ_Ω > 0 (the Θ_Ω → 0 limit is left undecided).

### 3.1 Principle of Switch Operation [VP Definition]

> **Switches do not erase fields. They multiply coupling constants, vacuum expectation values, and propagator prescriptions by 0. Virtual particles of switched fields (photon, gluon, Higgs) are cleared. Fields coupled through unswitched interactions are cleared only by applying emptying (b_s) (6-n).**

The switch setting a coupling constant to 0 (σ_g) yields a theory in which the interaction governed by that coupling disappears, which is consistent in real physics. Consistency of the vacuum-expectation-value switch (σ_H) and the propagator-prescription switches (σ_on, σ_off) is shown separately by Theorem 2 under Assumptions H10, H2, and H26.

A refined-layer designator can also multiply by values between 0 and 1 or greater than 1 (dimming and overdriving, 12.1, Assumption H24). Intermediate values of σ_g merely change the coupling strength and introduce no inconsistency. An intermediate value of σ_H is a state maintained by enforcement at a point that is not a solution of the equation of motion, and the prescription for intermediate values of σ_on and σ_off is placed under Assumption H24.

### 3.2 Ledger Principle: What Sources Curvature [VP Definition, Reality-Inspired]

> **Curvature is sourced solely by contents and the single vacuum energy chosen by the designator. All remaining energy is recorded in the ledger.**

$$
T^{\,\Omega}_{\mu\nu}=T^{\text{cont}}_{\mu\nu}+\rho_{\text{vac}}^{\Omega}\,g_{\mu\nu}
$$

The T_μν appearing in (1-1), (1-2), and (1-c) is this T^Ω. The ledger is the accounting record of the VP reservoir (A1). Energy recorded in the ledger is real, but does not participate in sourcing curvature.

| Recorded in the Ledger (Does Not Source Curvature) | Entering T^Ω (Sources Curvature) |
|---|---|
| Domain tension τ_Ω (1-4, 1-e, 6-e) | Contents: matter, light, field excitations, tachyon matter (1-g) |
| Switch-off cost Δρ_H (3-d, 3-h) | Vacuum energy chosen by the designator ρ_vac^Ω (emptied-domain default: 0) |
| Constant part of the vacuum residual shifted by switches (6-k) | Energy transferred from the ledger to contents (release in 3-h, withdrawal in 14.4) |
| Cleared VP and the VP reservoir (the reservoir remaining after the counterterms of ⑥ subtract the Λ⁴ and m²Λ² parts, 6-e, 6-n, A1) | |

**Rules**
1. Any field-generated constant part proportional to g_μν, that is, any vacuum-type part whose pressure is the exact negative of its energy density, is recorded in the ledger. The vacuum energy that sources curvature is not computed from fields; it is solely the ρ_vac^Ω chosen by the designator.
2. Transactions between the ledger and contents occur through only two channels: creation via ⑤ drawing energy from the VP reservoir (5-d, 14.4), and enforcement by ⑦ (all operations of Division ⑦: switch manipulation, disposition choices in 4-f (reclamation and release), and domain annihilation, 7-4). Energy transferred from the ledger to contents sources curvature from that instant onward; energy transferred from contents to the ledger ceases to source curvature from that instant onward.
3. While no transaction occurs, (1-c) holds for T^Ω alone. At the instant of a transaction, T^Ω is not conserved, so (1-1) is re-solved with the post-transaction T^Ω; total conservation of energy-momentum including the ledger is Assumption H15 (momentum follows the same treatment). However, on a boundary fixed by cognition (Assumption H31), even without a transaction the momentum component of (1-c) does not hold and (1-1) is not demanded.

**Real-world basis** [Reality]: Unimodular gravity (a theory of gravity in which fixing the metric determinant removes the constant part of vacuum energy from the gravitational field equations) uses the trace-free part of the Einstein equation (where the trace is the metric-contracted sum of diagonal components T = g^μνT_μν).

$$
R_{\mu\nu}-\frac14R\,g_{\mu\nu}=\kappa\Big(T_{\mu\nu}-\frac14T\,g_{\mu\nu}\Big)
$$

- Adding a constant ρ g_μν to T_μν leaves the right-hand side unchanged. The constant part of vacuum energy does not participate in sourcing curvature.
- Combining the Bianchi identity with energy conservation recovers the Einstein equation. Here the cosmological constant emerges as an **integration constant** not determined by the field equations (a constant arising upon solving differential equations and fixed by initial conditions), and any value is allowed.
- Whether this structure solves the cosmological constant problem depends on how that initial value is set. If the initial value is set by hand, the problem remains unchanged (Jiroušek, 2023).

**VP counterpart** [VP Definition]: VP places the designator in the role of that hand. ρ_vac^Ω is the integration constant chosen by the designator (for the base space, see the corollary interpretation of 7-7).

**What the hand holds: wall charge** [Reality + VP Interpretation, Assumption H28]

In 4 dimensions, the field strength 𝔈 of a 3-form gauge field behaves like a cosmological constant, adding 𝔈²/2 to the vacuum energy. When a membrane charged under that field is present, the value differs on the two sides of the membrane (Brown & Teitelboim, 1987-88) [Reality]. Unimodular gravity can be rewritten in generally covariant form using this 3-form (Henneaux & Teitelboim, 1989) [Reality]. It is a different formulation of the same unimodular gravity theory above.

$$
\rho_{\text{vac}}=\rho_0+\tfrac12\mathfrak{E}^2,\qquad \mathfrak{E}_{\text{in}}=\mathfrak{E}_{\text{out}}-q_\Omega
$$

- ρ₀ is the bare vacuum energy: the base-space integration constant minus the 3-form contribution, chosen by the Prime Designator. The values a designator can choose satisfy ρ_vac^Ω ≥ ρ₀.
- q_Ω is the wall charge. **For a designator to choose ρ_vac^Ω in a wall-enclosed domain means choosing the charge of the wall enclosing that domain.** That is why the chosen value holds only inside the domain and can differ from the outside. In the wall-less base space, the Prime Designator chooses ρ₀ and 𝔈_out directly.
- The emptied-domain default (ρ_vac^Ω = 0) is the state in which, for ρ₀ ≤ 0, the dark energy of the base space is canceled exactly by the wall charge (q_Ω = 𝔈_out ± √(−2ρ₀)).
- Because a sheet is also a wall, it can carry charge (1-i). A charged sheet makes the vacuum energy differ on its two sides. A charged wall experiences a pressure equal to the difference in ρ_vac across it. A charged wall must have no edge (a bulk wall is closed and satisfies this; a sheet with an edge cannot carry charge).
- This 3-form belongs to the gravitational sector. Hence its field-strength contribution ½𝔈² is not a ledger entry under Rule 1, but enters the curvature-sourcing ρ_vac^Ω, and it continues across walls as an exception to the rule in 3.3 that "fields on opposite sides of a wall are distinct fields" (Assumption H28).
- In the real Brown-Teitelboim mechanism, the membrane charge is a constant fixed by the theory (quantized in the Bousso-Polchinski setup), and the field strength changes only in discrete steps of that unit. Choosing the charge wall by wall to tune the value exactly is a VP interpretation.

**Point of divergence from reality** [VP Definition, Assumption H15]: Unimodular gravity removes only the **constant part** of vacuum energy. In real general relativity, the Bianchi identity enforces local conservation of curvature-sourcing energy-momentum (∇_μT^μν = 0): energy cannot appear or disappear at a point without flowing in or out. The closest real-world analogue to ledger transactions (Rule 2) is energy-momentum non-conservation in unimodular gravity. Unimodular gravity permits violation of energy-momentum conservation when the non-conserved part takes the form of a gradient ∂_νQ of some function Q, accumulating that part into an effective cosmological constant (a term sitting in the cosmological-constant slot of the field equations that may vary in time) (Josset, Perez & Sudarsky, 2017). However, the part accumulated there sources curvature as a cosmological constant. Because the VP ledger does not source curvature, this process is unique to VP. At the site of a transaction, (1-1) is re-matched to the post-transaction T^Ω. VP encodes this as Assumption H15, inspired by Axiom A1: if the vacuum is a real reservoir filled with virtual particles, then channels exchanging energy with that reservoir are also real.

### 3.3 Domains, Parent Space, and Incorporation [VP Definition, Reality-Inspired]

> **A domain is laid over its parent space, and whatever crosses the wall is incorporated into the domain.**

- **Parent space** (host, the outer space in which the domain is placed): a domain is overlaid onto a region of its parent space. The parent space of a refined-layer domain is the base space.
- **Wall**: the boundary of a domain is the surface where the domain's tachyon descends from the hilltop to the bottom (a half-kink). The wall carries energy per unit area (π/√2)τ_Ω ℓ_s = 𝒯_Ω/2 (the value of the integral in (1-i) taken from hilltop to bottom). The tension of a sheet (a full kink) is 𝒯_Ω.
- **Incorporation**: contents crossing inward through the wall switch their support from the parent space to the domain. Incorporated contents experience the domain's configuration (switches, δ_S, w, b).
- **The unit of incorporation is the atomic cell** [Reality-Inspired, VP Definition, Assumption H20]. An atomic cell W_I combines nucleus I with the portion of the electron field inside the region closer to that nucleus than to any other nucleus (its Voronoi cell, which coincides with the Wigner-Seitz cell in a monatomic Bravais-lattice crystal such as bcc iron). Even electrons delocalized across an entire crystal, such as conduction electrons in metals or electrons in covalent network solids, have their shares assigned by this spatial partition. This matches Voronoi charge partitioning (or Bader analysis) in quantum chemistry, which divides real space atom by atom to count electron shares [Reality]. Because the tail of an electron cloud belongs to the neighboring cell, no arbitrary threshold such as "what percentage of the cloud must be touched to count as crossing" is needed.
- **The criterion is set by the nuclear position.** At the wall of a bulk domain, any cell whose nucleus lies inside the wall is incorporated as a whole. Because a sheet (1-i) is one lattice cell thick, a nucleus virtually never lies inside the sheet itself; hence we pick a point x₀ on the mid-plane of the sheet and the unit normal n̂ pointing in the sheet's direction of advance, and take the decision width to be one layer of atomic cells. While inside the decision width, the contents of an incorporated cell receive as support the mid-plane value of the sheet (Θ_Ω = 1). The same applies to the portion of a cell protruding outside a bulk wall.

$$
W_I\subset\Omega\iff-\frac{a_{\text{cell}}}{2}<(\mathbf R_I-\mathbf x_0)\cdot\hat{\mathbf n}\le\frac{a_{\text{cell}}}{2},\qquad a_{\text{cell}}=n_{\text{N}}^{-1/3}
$$

  Here R_I is the position of nucleus I, and n_N is the local nuclear number density (a different symbol from the comprehension n of 10.1). a_cell is the cube root of the volume per nucleus. Because the interval is half-open (including only one endpoint), a nucleus sitting on the boundary is not doubly incorporated into two adjacent sheets, and stepping the sheet by a_cell incorporates every cell once without omission or overlap. Averaged over sheet orientation and position, n_N^(2/3) cells are incorporated per 1 m²: about 1.9 × 10¹⁹ in steel, corresponding to a single-layer thickness of about 0.23 nm [Reality Calculation].
- **Cells are not necessarily neutral.** In the interior of an elemental crystal where all atomic sites are equivalent by symmetry (bcc iron, fcc, hcp, diamond), each cell is neutral by symmetry [Reality]. In compounds such as ionic crystals, the cell's electron share does not exactly match the nuclear charge, leaving a slight net charge on both the incorporated layer and the remaining cut surface. In reality as well, freshly cleaved surfaces carry charge, such as potentials up to 1,000 V appearing on mica cleaved in vacuum [Reality: mica, Obreimoff 1930].
- Free particles not bound in matter (light, neutrinos, electrons in a beam) are evaluated individually by their own positions (Assumption H20).
- **Fields on opposite sides of a wall are distinct fields.** The domain's fields hang on the domain's support (Θ_Ω), while the parent space's fields hang on the parent space's support. Particles and force-carrying virtual particles switch from one field to the other at the wall.
- **A wall transmits only what both sides permit.** When both sides share the same configuration, everything passes across as if no wall were there; that is why a person walking in is not sliced at the wall. Anything disallowed on one side (light entering a domain with σ_on = 0, or virtual photons attempting to cross a domain with σ_off = 0) cannot cross.
- **The energy and momentum of what fails to cross** follow one of the three dispositions in (4-f) (total energy-momentum conservation including the ledger is Rule 3 of 3.2). The default is reclamation (Assumption H20). Consequently, a domain with σ_on = 0 appears not as a mirror, but as a black disk (14.3).
- **Vacuum expectation values belong to each field separately.** Even if the Higgs vacuum expectation value differs across the wall (v outside, 0 inside), the two values belong to distinct fields and need not match. There is no gradient or potential energy from a step in the vacuum expectation value at the wall.
- **When a domain disappears**, its incorporated contents disappear with the domain (10.3), and their energy remains by default as tachyon matter belonging to the contents of the parent space (1-d, 1-g). The designator may select one of the other dispositions in (4-f).

Real-world basis [Reality-Inspired]: In Sen's picture, open-string endpoints are attached to branes, so fields of strings attached to a single brane live only on that brane. Strings stretching between two branes also exist, and when branes coincide these strings become massless and mix the fields of the two branes. VP does not mix the fields of an overlaid domain and its parent space, allowing transitions only at the wall (Assumption H20).

Point of divergence from reality [Assumption H20]: In real quantum field theory, a wall between two regions with different vacuum expectation values carries gradient and potential energy. Estimated in a real scalar model, this is about 1 × 10²⁸ J per 1 m² between v and 0, and about 2 × 10²⁸ J for a kink between ±v [Reality Calculation]. Because the Standard Model Higgs is a complex doublet, there is no topologically stable wall, and the 0 side is not static unless held. VP eliminates this cost by making the fields on the two sides of the wall distinct.

---

## 4. ① Superior Tensor Tachyon Equation

### 4.1 Main Equations

$$
R_{\mu\nu\rho\lambda}=\kappa\,\mathbb{T}_{\mu\nu\rho\lambda}\tag{1-1}
$$

$$
\mathbb{T}_{\mu\nu\rho\lambda}=\mathcal{W}_{\mu\nu\rho\lambda}+\big(S\odot g\big)_{\mu\nu\rho\lambda},\qquad S_{\mu\nu}=\frac12\Big(\hat T_{\mu\nu}-\frac{\hat T}{6}\,g_{\mu\nu}\Big),\quad\hat T_{\mu\nu}=T_{\mu\nu}-\frac12T\,g_{\mu\nu},\quad\hat T\equiv g^{\mu\nu}\hat T_{\mu\nu}=-T\tag{1-2}
$$

$$
\nabla_\mu\nabla^\mu\phi_T+V'(\phi_T)=\frac{V'(\phi_T)}{\tau_\Omega}\,\mathcal{L}_{\text{SM}},\qquad V''(0)=m_T^2<0\tag{1-3}
$$

$$
\mathcal{V}(\phi_T)\equiv\tau_\Omega+V(\phi_T)\ge0,\qquad-\tau_\Omega\le V(\phi_T)\le0,\qquad V(0)=0,\quad V(\phi_{\min})=-\tau_\Omega\tag{1-4}
$$

⊙ denotes the Kulkarni-Nomizu product (a multiplication that constructs a curvature-type rank-4 tensor from two rank-2 tensors). [Reality]

$$
(A\odot B)_{\mu\nu\rho\lambda}=A_{\mu\rho}B_{\nu\lambda}+A_{\nu\lambda}B_{\mu\rho}-A_{\mu\lambda}B_{\nu\rho}-A_{\nu\rho}B_{\mu\lambda}
$$

**How to Read**
- (1-1) [Reality-Inspired, VP Definition]: The full curvature of space (the rank-4 tensor R) is determined by the Superior Tensor 𝕋.
- (1-2) [Reality-Inspired, VP Definition]: The second piece (S⊙g) is the **curvature determined by matter**, equivalent to the Einstein equation of reality (contracting the first and third indices under the curvature convention of 0.2 yields R_νλ = κT̂_νλ, i.e., G_μν = κT_μν). The T_μν entering here is T^Ω from the Ledger Principle (3.2). The first piece (𝒲) is the Weyl part (distortion, tidal deformation). In reality, aside from the part required by matter via the consistency condition (1-b), nothing fixes it, leaving a freely propagating part (gravitational waves, etc.); in the Superior Equation, when a designator specifies the Weyl tensor (w_s = 1), that free part is **determined by the tachyon** (1-a).
- (1-3) [Derivation, Assumption H3]: The tachyon is a ball perched on top of a hill. Because its squared mass is negative, even the slightest perturbation makes it roll down. This writes the slowly varying field approximation to the Sen action in terms of the canonical field φ_T (Chapter 3 symbol table). The right-hand side is the source term (the contribution by which other fields push or pull this field) arising because the support factor Θ_Ω multiplies the entire contents (the Θ_Ω𝓛_SM term in Chapter 3). Rearranging gives ∇_μ∇^μφ_T + V′(φ_T)(1 − 𝓛_SM/τ_Ω) = 0; that is, **the contents rescale the slope of the hill by a factor of (1 − 𝓛_SM/τ_Ω).** At the hilltop V′(0) = 0, so the source term also vanishes; as long as the tachyon is held at the hilltop, the hilltop remains a solution even in the presence of contents.
- The value of 𝓛_SM for the contents depends on their type. For free radiation, a single plane wave gives 0, while a superposition of several is nonzero pointwise with zero average. For the electromagnetic field it is (𝓔² − 𝓑²)/2 (where 𝓔 is the electric field and 𝓑 is the magnetic field): positive when the electric field dominates, negative when the magnetic field dominates.
- If 𝓛_SM exceeds τ_Ω, the sign of the parenthesis flips and the hilltop becomes a stable point. This sign flip comes from the VP coupling in which Θ_Ω directly multiplies 𝓛_SM (Assumption H3). In the Sen action of reality, the gauge field enters inside the square root multiplied by the tension function; this has the same form at weak fields, whereas at strong fields the tension factor merely decreases without flipping sign, and as the field approaches the string-tension-scale critical electric field, open-string pair production diverges (point of divergence from reality). Reaching this threshold requires an electric field 𝓔 = √(2τ_Ω/ε₀) ≈ 1.1 × 10²⁸ V/m (about 8.5 billion times the Schwinger critical field) [Reality Calculation, based on τ_Ω of a refined-layer domain] (τ_Ω = Δρ_H/(π√2), 6-e, Assumption H19, Appendix F.6). As long as the electric field builds up more slowly than pair production depletes it, ⑤ draws pairs from the vacuum (5-2) and the created pairs deplete the electric field (backreaction), preserving 𝓛_SM < τ_Ω.
- (1-4) [VP Definition, Reality-Inspired]: For space to exist, "space tension + tachyon height" must be positive (𝒱 > 0 while space stands, 𝒱 = 0 at the bottom). When the tachyon rolls all the way to the bottom, the sum vanishes and space disappears.

> **⑤ is the safety valve that keeps ①'s hill from flipping over.**

**Why "Superior"**: Four-dimensional curvature has 20 independent components (setting n = 4 in the n-dimensional Riemann-tensor count n²(n²−1)/12). The Einstein equation of reality fixes only 10 of them (the Ricci part) via matter and leaves the remaining 10 (the Weyl part) unfixed. In a domain with Weyl specification (w_s = 1, 1-a), the Superior Equation determines **all 20**. The 10 Ricci components are fixed by matter, while the 10 Weyl components are jointly fixed by the part required by matter (1-b) and the free part fixed by the tachyon.

> **Inside a domain with Weyl specification, there is not a single curvature component that was not produced by matter or the designator.**

**A tachyon is not superluminal** [Reality]: In modern physics, a tachyon does not mean a faster-than-light particle, but an **instability**. A perturbation of a field with negative squared mass does not transmit signals faster than light; it merely grows exponentially in place (Aharonov, Komar, and Susskind, 1969).

### 4.2 Supporting Equations

**(1-a) Weyl Design Equation** [Reality-Inspired, VP Definition, Assumption H5]

$$
\mathcal{W}=\mathcal{W}^{\text{src}}+w_s\,\mathcal{W}[\phi_T]+\big(1-w_s\big)\,\mathcal{W}^{\text{free}},\qquad\mathcal{W}_{\mu\nu\rho\lambda}[\phi_T]=\xi\,\mathbb{P}_W\big[B\odot B\big]_{\mu\nu\rho\lambda},\qquad B_{\mu\nu}\equiv\nabla_\mu\nabla_\nu\phi_T
$$

- 𝒲^src is the part required by matter via the consistency condition (1-b) (the matter part). Whenever matter is present it is always present, and the designator cannot erase it. The tidal distortion (curvature that stretches and squeezes objects) around a star or a person belongs to this part. Tidal fields from matter outside the domain also cross the wall into 𝒲^src (the matter part). The condition selecting the matter part is the absence of incoming gravitational radiation at the domain boundary (corresponding to the retarded solution in the linear approximation).
- 𝒲^free is the remainder not required by matter (the free part). In reality nothing fixes it; gravitational waves entering from outside or propagating freely belong to this part.
- Basis [Reality-Inspired]: This parallels the decomposition in electromagnetism into the part generated by charges (the retarded solution) and the free radiation part propagating without charges. In weak gravity (the linear approximation), the Weyl tensor satisfies a wave equation sourced by matter and decomposes in the exact same way.
- **Weyl specification** w_s ∈ {0, 1} [VP Definition]: When w_s = 1, the designator fixes the free part through the tachyon. When w_s = 0, nothing fixes the free part, just as in reality. Weyl specification requires enforcement authority (7-4). The emptied-domain default is w_s = 1, and the base space has w_s = 0 (Chapter 12, Theorem 8).
- **The consistency condition takes precedence** [VP Definition]: Specifying the Weyl tensor does not erase the matter part. What the designator determines is only the free part. Thus, even when matter enters a domain with Weyl specification, it exerts gravity on its surroundings as usual. Instead, there are no incoming gravitational waves from outside and no ripples unpermitted by the designator.
- **Gravity has no switchable force piece** [VP Definition]: For the photon, the force-carrying piece (σ_off) and the propagating piece (σ_on) can be switched off separately. In gravity, the propagating piece is the free part, governed by Weyl specification (w_s). The force-carrying piece consists of the matter part and the Ricci part, which the consistency condition (1-b) binds to matter and therefore cannot be switched off.
- ℙ_W is the Weyl projection (the operation that strips away all traces to leave only pure distortion, i.e., tidal deformation), ξ is a coupling constant (mass dimension −2), and B is the curvature (Hessian) of the tachyon field. Only tachyon contributions that do not violate the consistency condition on their own, i.e., divergence-free configurations, are permitted (1-b; existence of solutions is treated in 4.3).
- In a domain with Weyl specification (w_s = 1), if the tachyon sits flat at the hilltop, then B = 0 and the free part vanishes. If there is no matter anywhere inside or outside the domain, then 𝒲 = 0 and the Ricci part is proportional to g_μν. The domain becomes a **maximally symmetric space** (a space identical at every point and in every direction). If ρ_vac^Ω = 0, it is completely flat. Choosing ρ_vac^Ω = 0 is possible when ρ₀ ≤ 0 (3.2).
- Basis: This shares the structure of the Gauss equation, in which the intrinsic curvature of a surface is determined by the square of its extrinsic bending (the second fundamental form).

**(1-b) Weyl Consistency Condition** [Reality]

$$
\nabla^\mu\mathcal{W}_{\mu\nu\rho\lambda}=\nabla_\rho S_{\nu\lambda}-\nabla_\lambda S_{\nu\rho}
$$

This is the four-dimensional identity stating that the divergence of the Weyl tensor equals the curl of the Schouten tensor (the Cotton tensor).

**VP Correspondence** [VP Definition, Assumption H5]: The matter part of the Weyl tensor (𝒲^src) is determined by this equation, and any part added by the tachyon is restricted to divergence-free configurations that do not violate it (1-a).

**(1-c) Energy Conservation** [Reality]

$$
\nabla^\mu G_{\mu\nu}=0\;\Longrightarrow\;\nabla^\mu T_{\mu\nu}=0
$$

Follows automatically from the Bianchi identity.

**VP Correspondence** [VP Definition, Assumptions H15, H28, H31]: Here T_μν is T^Ω from the Ledger Principle (3.2) (including the 3-form contribution ½𝔈² g_μν and wall stresses). At a charged wall, the jump in ½𝔈² combines with the pressure acting on the wall and the wall's motion to maintain conservation (Assumption H28). At sites of ledger transactions, (1-1) is re-matched to the post-transaction T^Ω, and total energy including the ledger is conserved (3.2 Rule 3, Assumption H15). On edges and crease lines of a sheet fixed by cognition (Assumption H31), the momentum associated with the brane pulling on the boundary is not conserved, so the spatial components of (1-c) do not hold. Because the boundary is stationary with respect to the domain lattice, the energy component holds. Equation (1-1) is not imposed along boundary lines fixed by cognition (just as at ledger-transaction instants, 3.2). The gravitational boundary condition is chosen so that the asymptotic mass of a held sheet equals its energy 𝒯_Ω A/c². Elsewhere, (1-c) holds at every point.

**(1-d) Tachyon Equation of Motion and Energy Exchange** [Reality, Derivation, Assumption H3]

$$
T^{(T)}_{\mu\nu}=\partial_\mu\phi_T\,\partial_\nu\phi_T-g_{\mu\nu}\Big(\frac12\partial_\alpha\phi_T\,\partial^\alpha\phi_T-V(\phi_T)\Big)\;\Longrightarrow\;\nabla^\mu T^{(T)}_{\mu\nu}=\big(\nabla_\alpha\nabla^\alpha\phi_T+V'(\phi_T)\big)\,\partial_\nu\phi_T
$$

$$
\nabla^\mu T^{(T)}_{\mu\nu}=\frac{V'(\phi_T)}{\tau_\Omega}\,\mathcal{L}_{\text{SM}}\,\partial_\nu\phi_T=-\,\nabla^\mu T^{(\text{SM})}_{\mu\nu}
$$

- The first line is the identity obtained by computing the divergence of the tachyon energy-momentum contribution [Reality]. Substituting (1-3) gives the second line [Derivation, Assumption H3]. Here T^(SM) is the energy-momentum tensor of the Θ_Ω𝓛_SM term.
- What is conserved is the **sum** of the tachyon contribution and the contents contribution (1-c) [Derivation, Assumption H3]. When the tachyon moves, Θ_Ω changes, and the tachyon and contents exchange energy accordingly.
- When there are no contents (𝓛_SM = 0), the exchange vanishes and the tachyon contribution is separately conserved. In that case (1-3) reduces to its sourceless form and follows from (1-c) alone wherever ∂_νφ_T ≠ 0. Equation (1-3) itself is derived by rewriting the Chapter 3 action in terms of the canonical field φ_T and varying it. If the wall carries charge, the tachyon and contents contributions exchange force with the 3-form contribution (the difference in ρ_vac across the wall), so the sum of all three is conserved (Assumption H28). Equation (1-3) takes the above form inside the domain away from the wall, whereas at the wall the force from the coupling term is added (the wall worldvolume W is the lattice-cell face occupied by the tachyon kink and is not a new dynamical variable; the edges and crease lines of a sheet are boundary conditions fixed by cognition with respect to the domain lattice, Assumption H31).
- The canonical forms (1-3) and (1-d) hold in the slowly varying regime where the magnitude of (∂φ_T)² is much smaller than 𝒱. During the roll toward the bottom, dφ̃_T/dt → 1 (1-g), breaking this condition, so that regime is governed directly by the full Sen action (1-g). Oscillations around the bottom of the canonical potential lie outside this condition and are not motions of the Sen action (1-e, 1-g). The form of the energy exchange is identical in both descriptions.

**(1-e) Support Factor** [Reality]

$$
\Theta_\Omega(\phi_T)=\frac{\mathcal{V}(\phi_T)}{\tau_\Omega}\in[0,1]
$$

(For the cosh form, the range is (0, 1], with 0 reached as the bottom limit.) Basis: **Sen's conjecture** in string theory. The depth of the tachyon potential minimum equals the original brane tension, the state at the minimum is the braneless state, and no open-string excitations exist around it. When this permission reaches 0, fields living on it are not defined in any state.

**(1-f) Explicit Example of the Tension Function** [Reality]

$$
\mathcal{V}(\tilde\phi_T)=\frac{\tau_\Omega}{\cosh\!\big(\tilde\phi_T/(\sqrt2\,\ell_s)\big)}
$$

This is the form used for unstable branes in superstring theory (ℓ_s is the string-length unit of Chapter 3 and (1-i), and φ̃_T is the field in the Chapter 3 Sen action). The illustrative polynomial V = τ_Ω[(φ² − 1)² − 1] (where φ is a dimensionless field scaled so that the minima lie at φ = ±1, used only on the interval |φ| ≤ 1) is a toy model satisfying the same conditions, while formal calculations use this form.

**(1-g) Rolling Tachyon and Tachyon Matter** [Reality]

$$
\rho_T=\frac{\mathcal{V}}{\sqrt{1-\dot{\tilde\phi}_T^{\,2}}},\qquad p_T=-\,\mathcal{V}\sqrt{1-\dot{\tilde\phi}_T^{\,2}}
$$

When there are no contents (𝓛_SM = 0) and the background is flat and homogeneous, energy conservation keeps ρ_T constant. When contents are present, energy is exchanged with them as in (1-d). As 𝒱 → 0, √(1 − (dφ̃_T/dt)²) → 0 and the pressure vanishes. The result is a **pressureless gas**, tachyon matter (Sen, 2002).

> **Even when space disappears, the energy of that space does not disappear. By default, it remains as pressureless dust.**

**VP Correspondence** [VP Definition]: In terms of the Ledger Principle (3.2), τ_Ω, which behaves like a vacuum at the hilltop and sits in the ledger, is transferred by default during the roll into pressureless dust, i.e., curvature-producing contents. Only when space disappears does the tension of that space acquire weight. This transfer accompanies the enforcement action of ⑦ releasing the domain (10.3), and the designator may alternatively leave it in the ledger via reclamation in (4-f).

- The dust remains in the parent space of that domain (3.3).

(Equation label (1-h) is not used.)

**(1-i) Walls and Kinks** [Reality + VP Definition]

$$
\mathcal{T}_\Omega=\int_{-\infty}^{\infty}\mathcal{V}(\tilde\phi_T)\,d\tilde\phi_T=\pi\sqrt2\,\tau_\Omega\,\ell_s,\qquad\ell_s=a_s\ \ (\text{in refined-layer domains: }\ell_P)
$$

- Basis [Reality]: From an action of the same form as the Sen tachyon action term in Chapter 3, Sen (2003) obtained a wall solution (a kink) with **zero thickness and finite tension**. It is a solution in which the tachyon crosses from one minimum over the hilltop to the opposite minimum. The energy lies strictly on a single surface, and the energy per unit area is the integral of the tension function. The equation above is the direct integral of the cosh form (1-f). The wall of a bulk domain is a half-kink descending once from the hilltop to a minimum, so its integration interval is [0, ∞) and its tension is 𝒯_Ω/2 = (π/√2)τ_Ω ℓ_s. Only a sheet (full kink) has tension 𝒯_Ω. It is called a "half-kink" to distinguish it from an "anti-kink" (anti-brane).
- ℓ_s is the string-length unit measuring φ̃_T (1-f). It is set equal to the cell size a_s of the domain (7-2) (Assumption H19). In a refined-layer domain it equals ℓ_P.
- **Sheet**: A domain spread out onto a single surface is a kink (Assumption H21). Θ_Ω = 1 holds only on the midplane, while Θ_Ω = 0 on both sides. The solution has zero thickness, and the lattice regularizes it to a single cell (a_s, or ℓ_P in a refined-layer domain) (6-o). The contents of a cell incorporated within the decision width receive the sheet midplane value (Θ_Ω = 1) as support while inside the decision width (3.3). The same holds for the portion of a cell protruding outside a bulk wall.
- **A flat wall stands on its own**: A kink cannot unwind because the two sides lie in distinct minima (it is topologically protected). It does not collapse under tension (Assumption H21). A sheet with an edge lacks topological protection, yet as a sheet defined by cognition it does not unwind on its own, and because cognition fixes its edge as a boundary condition, when the edge lies in a single plane the flat shape is the unique stable equilibrium supported by tension alone (Assumption H31). However, a charged infinite sheet experiences a pressure equal to the ρ_vac difference Δρ across its two sides, so if Δρ ≠ 0 it accelerates at Δρ c²/𝒯_Ω unless held (3.2, Assumption H28). Even a difference on the scale of base-space dark energy (about 5 × 10⁻¹⁰ J/m³) produces about 1.2 × 10⁻³ m/s² on a refined-layer sheet, so keeping it in place requires holding by enforcement authority. A face of a closed sheet with fixed crease lines bulges slightly and comes to rest if the pressure difference is smaller than 2𝒯_Ω/a (about 8.0 × 10¹⁰ Pa for a 1 m face). For any sheet, once no cognizing agent remains, it disappears together with the domain (7-5, 10.3).
- **A curved wall tends to shrink**: A surface under tension pulls inward to reduce its area, like a soap bubble [Reality]. The wall enclosing a bulk domain is a half-kink with tension 𝒯_Ω/2 (1-i) and shrinks unless held (a bulk wall lies outside Assumption H31 and is held together with the bulk, Assumption H21). If the wall carries charge so that ρ_vac differs on its two sides, a pressure equal to that difference acts alongside tension (3.2, Assumption H28); when that pressure pushes outward, the wall shrinks only if the pressure is weaker than the inward pull of tension (for a difference on the scale of base-space dark energy, tension wins whenever the radius is smaller than about 7.6 × 10¹⁹ m).
- **Walls grow lighter as cells shrink**: Tension is proportional to the cell size. In a primitive-layer space where the cell size is taken indefinitely toward zero, the tension goes to 0, and the force shrinking a closed wall goes to 0 along with it (13.3).
- **Orientation**: Depending on which minimum the tachyon crosses from and to, a sheet has a front and a back (kink and anti-kink; an anti-kink is a sheet of opposite orientation corresponding to an anti-brane, distinct from the "half-kink" of a bulk wall). For a sheet with an edge, both sides lie in the same minimum so orientation is not fixed topologically; the designator who erects the sheet specifies its front and back (Assumption H33). The sign of the charge on a charged wall is paired with this orientation (3.2).
- **Walls have weight**: Wall stress pulls only along tangential directions and is therefore not proportional to g_μν. It cannot enter the ledger and produces curvature as contents (3.2 Rule 1). At refined-layer domain values, a sheet (full kink) carries 4.0 × 10¹⁰ J per m², equivalent in mass to about 0.45 mg, and a bulk wall (half-kink, 𝒯_Ω/2) carries half of that: 2.0 × 10¹⁰ J, or about 0.22 mg. However, in general relativity of reality, test particles around an infinite flat wall are repelled rather than attracted (because the tangential pressure is the negative of the energy density; Vilenkin 1983, Ipser and Sikivie 1984). For a finite sheet whose edge is fixed by cognition, the asymptotic mass is set equal to its energy 𝒯_Ω A/c² (Assumption H31).
- **Walls can carry charge** (3.2, Assumption H28). A charged wall must have no edge (gauge invariance of the coupling term, i.e., charge conservation). A bulk wall is closed and satisfies this automatically. A sheet with an edge cannot carry charge.

### 4.3 On the Existence of Solutions [Reality-Inspired, VP Definition]

In a domain with Weyl specification (w_s = 1), the Superior Equation is an overdetermined system with more imposed conditions (20 components; the consistency condition is an integrability condition following from them) than unknowns (the metric and the tachyon field). When w_s = 0, the 10 Weyl components remain free, giving the same system strength as the Einstein equation of reality coupled to one scalar field. In a domain with Weyl specification, solutions do not exist for arbitrary configurations, but only for special configurations where all conditions are satisfied simultaneously.

- Simplest solution: When the tachyon sits flat at the hilltop, there are no contents, and the vacuum energy ρ_vac^Ω chosen by the designator is 0 (selectable when ρ₀ ≤ 0, 3.2), the space is completely flat. At the hilltop V′(0) = 0, so (1-3) is automatically satisfied as well. Because τ_Ω sits in the ledger, it does not enter this condition (3.2). This is the emptied-domain default (when ρ₀ ≤ 0).
- When contents are present, the matter part of the Weyl tensor is fixed by the consistency condition (1-b), so the designator only needs to match the free part (1-a). Consequently, when matter enters a domain with Weyl specification, no additional conditions arise for the designator to satisfy.
- Consequence: Opening a domain with Weyl specification (w_s = 1) means **selecting a configuration that satisfies all 20 conditions simultaneously**. Knowledge of ① is required to pinpoint this configuration (the tachyon at the hilltop). Mismatch in the pinpointed configuration accumulates with distance (Assumption H6), determining the spatial extent of the domain (7-2).
- Caveat: Because this equation is a VP Definition, its solution structure has never been studied mathematically. The assessment above follows from the structure of the equation.

---

## 5. ② Exterior Gauge Photon Equation

### 5.1 Main Equations

$$
dF=0,\qquad d\star F=\sigma_{\text{off}}\star J\tag{2-1}
$$

$$
\Delta^{\Omega}_{\mu\nu}(k)=-i\,g_{\mu\nu}\Big[\sigma_{\text{off}}\operatorname{PV}\frac{1}{k^2}-i\pi\,\sigma_{\text{on}}\,\delta(k^2)\Big]\tag{2-2}
$$

- (2-1): Maxwell's equations (the laws of electricity and magnetism) written using the exterior derivative d. For σ_off = 1 this is identical to the equation of reality [Reality]. Even in the classical equation, σ_on is not a new term, but governs solution selection (choosing the Green function applied to the field source) [VP Definition]. When σ_off = 0, the first piece of (2-h) (the time-symmetric part) is not generated and (2-1) becomes a sourceless equation. Among its solutions, the radiation accompanying charges is fixed by the second piece of (2-h), ½(G_ret − G_adv)J, and governed by σ_on. When σ_on = 0, no sourceless solutions (free radiation and the second piece of (2-h)) are admitted (2-d, 14.3).
- (2-2): Switches are attached to the two pieces obtained by splitting the photon propagator via the Sokhotski-Plemelj formula [Reality].

$$
\frac{1}{k^2+i\epsilon}=\operatorname{PV}\frac{1}{k^2}-i\pi\,\delta(k^2)
$$

(Here ε is an infinitesimal sent to 0⁺ and is distinct from the thermodynamic-dimension parameter ε of Appendix A.)

- Here the photon propagator is taken in Feynman gauge (ξ = 1) within covariant gauge fixing (Assumption H29). Because photon ghosts do not couple to the photon (an Abelian gauge theory), they do not appear in (2-2) or (2-c′).

| Piece | Meaning | Switch |
|---|---|---|
| δ(k²) | Real light (on-shell) | σ_on |
| PV(1/k²) | Virtual photon (off-shell, force-carrying only) | σ_off |

### 5.2 Supporting Equations

**(2-a) Charge Conservation** [Reality]

$$
\partial_\mu J^\mu=0
$$

- For σ_off = 1: Because applying the exterior derivative twice always yields zero (d² = 0), this follows automatically from (2-1).
- For all switch combinations: 𝓛_SM is invariant under a simultaneous global phase rotation of charged fields. This symmetry survives regardless of switch settings, and every symmetry yields a conserved quantity (Noether's theorem) [Reality]. Charge is therefore conserved in every combination. The "if positive, then negative" rule of ⑤ originates here.

**(2-b) Gauge Symmetry and Ward Identity** [Reality]

$$
A\to A+d\theta\;\Rightarrow\;F\to F,\qquad k^\mu\mathcal{M}_\mu(k)=0
$$

**(2-c) Quantum-Level Prescription: Massless Extension of the Fakeon** [Reality-Inspired, VP Definition]

When σ_on = 0, the photon is treated via the **fakeon prescription** (the purely virtual particle quantization proposed by Anselmi). Thresholds passing through that particle are removed in their entirety from the optical theorem.

$$
2\,\operatorname{Im}\mathcal{M}_{ii}=\sum_{f\,\not\ni\,\gamma_{\text{on}}}\big\lvert\mathcal{M}_{fi}\big\rvert^2,\qquad\text{condition: }k^\mu\mathcal{M}_\mu=0\ \text{(2-b) preserved}
$$

- Basis in reality: For **massive** fields, perturbative unitarity of the fakeon prescription has been proved to all orders (Anselmi, 2018).
- VP Definition (Assumption H2): Applying this to a massless gauge field is a VP Definition, subject to the condition that the Ward identity be preserved. The fakeon prescription of reality (Anselmi, 2021) does not treat massless fields as fakeons (massless fields must be physical particles), because a massless fakeon violates causality not merely at the microcausal scale but out to arbitrarily long distances. The same paper notes that if a massless field is a fakeon, the cancellation of infrared divergences is not guaranteed either. VP accepts long-range causality violation (14.3, advanced echo). This is a point of divergence from reality.

> [!warning] Principal value alone does not suffice
> Inserting the principal value (PV) directly into quantum calculations yields the Wheeler-Feynman propagator, breaking renormalizability, unitarity, and stability (Anselmi, 2020). Equation (2-2) is a classical and tree-level picture; the rigorous rules are (2-c) for σ_on = 0 and (2-c′) for σ_off = 0.

**(2-c′) Quantum Prescription for Light-Only Electromagnetism: σ_off = 0, σ_on = 1** [Reality Calculation + VP Definition, Assumption H26]

The switches act not on the bare propagator, but on the **full two-point function** (dressed propagator, including all loop corrections such as the effect of photons coupling to electron pairs). Here σ_on governs only the pole at k² = 0 (real light), while σ_off governs everything else (the principal-value piece and the electron-pair continuum).

$$
\Delta^{\Omega}_{\mu\nu}(k)=\sigma_{\text{off}}\,\Delta^{\text{off-pole}}_{\mu\nu}(k)-\pi\,\sigma_{\text{on}}\,g_{\mu\nu}\,\delta(k^2)
$$

- For the bare propagator, Δ^off-pole = −i g_μν PV(1/k²), recovering (2-2). The pole strength (residue) equals 1 in the standard renormalization scheme where charge is measured at k² = 0 [Reality].
- When σ_on = σ_off = 0, Δ^Ω = 0 (in both (2-2) and the equation above; the fakeon principal value of (2-c) is also switched off by σ_off). With no photon lines, charges exchange nothing with photons. For charged fields, this is equivalent to a theory with zero electromagnetic coupling, and photons do not appear. The remaining interactions follow σ_H and σ_g (entry 8 of Table A in Chapter 12 has all three set to 0 and is therefore a free field theory).
- **The principal value does not regenerate.** Because the switches act on the function that already includes all loop corrections, when σ_off = 0 there is no room from the outset for loops to revive the principal value.
- **The force between static charges vanishes to all orders** [Reality Calculation]. Because the photon field appears quadratically in the action, integrating it out yields the current-current coupling J·Δ·J without approximation (Gaussian integration). The energy of static charges is the spatial Fourier transform of Δ evaluated at k⁰ = 0, where the δ(k²) piece has support only at the single point k = 0 and therefore vanishes. Since every photon line attached to a static charge carries k⁰ = 0, higher-order terms vanish for the same reason. The Coulomb force is identically zero.
- **At first order, there is no potential energy even between moving charges** [Derivation, Assumption H26]. In the effective action, the principal-value piece generates the real part (interaction energy), while the δ(k²) piece generates the imaginary part (probability of emitting real light) [Reality]. When σ_off = 0, all that survives at first order is the probability of emitting and absorbing light.
- **Real light still interacts with matter** [Reality]. The electron-photon vertex remains intact. Thomson and Compton scattering, absorption, and emission, in which incoming and outgoing photons all have k² = 0, have internal electron lines rather than internal photon lines at tree level and are therefore unaffected by the switch (internal photons in radiative corrections follow (2-c′)). Light scatters off charges and is therefore visible. [VP Interpretation, Assumption H26] However, because atoms unbind when σ_off = 0 (Chapter 12, Table A, entries 5-8), what is seen is a dispersing cloud of electrons and nuclei that has lost its form.
- **The price is microcausality** [Reality + VP Definition]. The kernel retaining only the k² = 0 piece is the Hadamard function in position space (the principal-value form of 1/x²) and is therefore nonzero outside the light cone. That alone is not a violation: the Feynman propagator of real QED contains the same piece, whereas the commutator kernel required by microcausality (the Pauli-Jordan function, ε(k⁰)δ(k²)) vanishes outside the light cone. The violation arises from removing the principal-value piece. In reality, the principal-value piece combines with the antisymmetric piece iπε(k⁰)δ(k²) to form the retarded function supported solely inside the future light cone (2-h), whereas this prescription keeps only the time-symmetric absorptive piece, so the kernel linking currents cannot take a retarded form. The argument that "having an absorptive part necessarily entails a principal-value part" comes from the Kramers-Kronig relation (which ties together the real and imaginary parts of a causal response), and that relation holds only for causal functions. Within this prescription, that argument therefore does not apply. On the opposite side, the fakeon for σ_on = 0 also stands at the cost of abandoning microcausality [Reality: Anselmi, 2019]. Both switches pay the price of causality; on the σ_on = 0 side, because the field is massless, the violation is not confined to microcausality and extends without distance limit (Anselmi, 2021). Because the action is symmetric and time-translation invariant, energy is conserved.
- **Second-order residual** [VP Interpretation, Assumption H26]. In second-order processes exchanging two real photons (box diagrams), two δ(k²) pieces are linked by electron propagators, which can induce a weak residual interaction between moving charges. For static charges it vanishes for the reason given above. Its magnitude and distance dependence have not been computed. VP assumes that this residual cannot bind atoms. The descriptions "ignore one another", "no force between charges", and "no electric force" in entries 5-8 of Table A in Chapter 12 rest on the vanishing force between static charges together with this assumption.
- **Rejected prescriptions** [VP Definition, Derivation]: (The calculations of the inconsistencies are derivations.) Filtering the photon field to k² = 0 at the vertex (multiplying the vertex by δ(k²)) gives the same tree-level answer as the prescription above, but fails in four ways: the mass dimension of the action is shifted by −2; an internal photon line joining two vertices produces the ill-defined product δ(k²)²; retaining it alongside the ordinary vertex double-counts; and the coupling strength of light cannot be assigned independently (the Ward identity (2-b) locks it to the charge e). Replacing δ(k²) with a Kronecker delta fixes the dimension, but both in continuous momentum and on an infinitely large lattice the locus k² = 0 has measure (volume) zero, so integration makes the coupling vanish identically (on a Euclidean lattice it reduces to the single point k = 0). Light would then pass through matter like a phantom. A prescription that deletes closed loops while keeping open scattering is also not used: because the absorptive part of a loop equals the sum of open-scattering probabilities (optical theorem), probability conservation would break.

**(2-d) Time-Symmetric Interpretation** [Reality]

$$
\operatorname{PV}\frac{1}{k^2}\;\longleftrightarrow\;\frac12\big(G_{\text{ret}}+G_{\text{adv}}\big)
$$

**VP Correspondence** [VP Definition]: In electromagnetism with light switched off, no propagating light remains, leaving only direct forces exchanged between charges (Wheeler-Feynman time-symmetric direct action; since absorber theory recovers retarded radiation by adding ½(G_ret − G_adv) from the absorber's response, the picture here omits that response).

**(2-e) Thermal Radiation Cutoff** [Reality + VP Definition]

$$
j=\sigma_{\text{on}}\,\sigma_{\text{SB}}\,T^4\qquad(\text{for }\delta_S=1)
$$

When σ_on = 0, heat cannot be emitted or absorbed by radiation. When δ_S = 0, temperature itself is undefined and this equation does not hold.

- Even when σ_on = 0, if σ_off = 1 then **near-field heat transfer** remains. When the gap between two bodies is shorter than the thermal wavelength (a few μm at room temperature), fields bound to charges (evanescent waves, waves bound to a surface that do not propagate far) carry heat across the gap. At a 150 nm gap, 8.4 times the blackbody limit has been measured [Reality]. Even in dark mode, bodies in contact share body heat.

**(2-f) Casimir Energy** [Reality + VP Definition]

$$
\frac{E_C}{A}=-\,\sigma_{\text{off}}\,\frac{\pi^2\hbar c}{720\,\ell^3}
$$

This has been confirmed experimentally since Lamoreaux's 1997 measurement. Jaffe (2005) showed that it can be computed as a relativistic quantum force between charges without invoking zero-point energy. VP adopts the former viewpoint (reality of virtual particles, A1) and computes the exchange of those real virtual photons in Jaffe's inter-charge force form. Hence it is governed by σ_off (photon VPs also follow σ_off, 6-n).

(Equation label (2-g) is not used.)

**(2-h) Dirac Decomposition: Classical Counterpart of (2-2)** [Reality]

$$
G_{\text{ret}}=\underbrace{\tfrac12\big(G_{\text{ret}}+G_{\text{adv}}\big)}_{\text{time-symmetric part: }\sigma_{\text{off}}}+\underbrace{\tfrac12\big(G_{\text{ret}}-G_{\text{adv}}\big)}_{\text{radiation field: }\sigma_{\text{on}}}
$$

- This is Dirac's (1938) decomposition. The first piece is the time-symmetric part: it carries the entire Coulomb-field contribution diverging near the charge (reducing identically to the Coulomb field for a static charge), while far from an accelerating charge it forms a standing wave superposing outgoing and incoming radiation in equal halves, with zero net energy flux. The second piece is a solution to the homogeneous equation, i.e., pure radiation supported strictly on the mass shell. However, in momentum space this second piece is iπε(k⁰)δ(k²), which is odd in k⁰ (and vanishes outside the light cone), whereas the δ(k²) piece of (2-2) is the even Hadamard form, so the two are not the same function. When σ_off = 0, the surviving second piece carries an advanced contribution −½G_adv.
- When both switches equal 1, the ordinary retarded solution is recovered. Equation (2-d) is the first half of this identity. Equation (2-h) labels the classical pieces assigned to the two switches, while the classical limit of a domain with switches turned off is determined by the classical Green function emerging from the kernels of (2-c) and (2-c′) [VP Definition].

---

## 6. ③ Posterior Scalar Boson Equation

### 6.1 Main Equations

$$
V(H)=-\mu^2\lvert H\rvert^2+\lambda\lvert H\rvert^4,\qquad\langle H\rangle=\sigma_H\frac{v}{\sqrt2},\quad v=\frac{\mu}{\sqrt\lambda}\tag{3-1}
$$

$$
m_W=\frac12 g\,\sigma_Hv,\qquad m_Z=\frac12\sqrt{g^2+g'^2}\,\sigma_Hv,\qquad m_f=\frac{1}{\sqrt2}y_f\,\sigma_Hv\tag{3-2}
$$

For σ_H = 1, this is the Higgs mechanism verbatim [Reality]. Here v is about 246 GeV, and σ_H acts on v [VP Extension, Assumption H3].

### 6.2 Supporting Equations

**(3-a) Sign Inversion: Inheritance from ①** [Reality]

$$
V''\Big\vert_{h=0}=-\mu^2<0\quad\longrightarrow\quad V''\Big\vert_{h=v}=+2\mu^2=m_H^2
$$

(Here h is the real component of the Higgs field, |H|² = h²/2.) The negative curvature at the top (tachyonic mass) flips to positive (true mass) after rolling down. **Mass is the curvature "after" rolling down.** Switching off ③ means enforcement authority holds the Higgs at the top (7-4); it is a scaled-down version of ① [VP Interpretation].

**(3-b) Fixed ρ Parameter (rho parameter)** [Reality]

$$
\rho_{\text{ew}}\equiv\frac{m_W^2}{m_Z^2\cos^2\theta_W}=1,\qquad\cos\theta_W=\frac{g}{\sqrt{g^2+g'^2}}
$$

**(3-c) Conservation of Degrees of Freedom** [Reality]

$$
4=3+1
$$

Of the 4 components of the Higgs doublet, 3 are eaten as the longitudinal components of W⁺, W⁻, and Z, and 1 remains as the Higgs boson.

**(3-d) Switch-Off Cost** [Reality Estimate + VP Definition]

$$
\Delta\rho_H=\frac{\mu^4}{4\lambda}=\frac{m_H^2v^2}{8}\approx1.19\times10^{8}\ \text{GeV}^4\approx2.5\times10^{45}\ \text{J/m}^3
$$

(Based on m_H ≈ 125.25 GeV, v ≈ 246.22 GeV.) In 1 cubic meter, this equals **the entire energy emitted by the Sun over about 200 billion years**. The payment source is the VP energy bound by ⑥.

**(3-e) Atomic Dissolution** [Reality]

$$
r_B=\frac{\hbar}{m_e c\,\alpha}\;\xrightarrow{\ \sigma_H\to0\ }\;\infty
$$

(Here m_e is proportional to σ_H, 3-2.)

**(3-f) Nucleon Mass Budget** [Reality, VP Definition]

$$
m_N\simeq\underbrace{\sigma_H\sum_q m_q}_{\approx1\%}+\underbrace{\sigma_g\,c_N\Lambda_{\text{QCD}}}_{\approx99\%}
$$

(Here Σ_q m_q is the sum of the masses of the three quarks making up the nucleon, m_q is the quark mass at σ_H = 1, and c_N is a dimensionless coefficient.)

The sum of the masses of the quarks making up a nucleon is about 1% of the nucleon mass [Reality]. VP stipulates that σ_H acts only on this share and that Λ_QCD does not vary with σ_H [VP Definition]. In reality, even holding Λ_QCD fixed and setting the u and d quark masses to 0 reduces the nucleon mass from 939 MeV to about 870 MeV, and the strange-quark sea contribution also drops out (Quigg & Shrock, 2009). Holding the high-scale coupling fixed eliminates the heavy-quark thresholds, so Λ_QCD itself also becomes smaller. This is a point of divergence from reality. The remainder is generated by ④ (4-b). For intermediate switch values, the dimming ratio r_g enters in place of σ_g (12-c) [VP Definition].

**(3-g) Residual Mass** [Reality, Reality Estimate]

Even when σ_H = 0, if ④ is turned on, quark condensation breaks electroweak symmetry and W/Z acquire mass. Quarks and leptons have mass 0 (Quigg & Shrock, 2009).

$$
m_W\big\vert_{\sigma_H=0}\approx\frac{g\,\bar f_\pi}{2}\approx28\ \text{MeV},\qquad m_Z\big\vert_{\sigma_H=0}\approx32\ \text{MeV}\qquad(\text{in the chiral limit }\bar f_\pi\approx87\ \text{MeV})
$$

This is about 2,800 times lighter than the present W mass (about 80.4 GeV).

**(3-h) The Switch-Off Cost Is Not a Gravitational Source** [Reality Calculation + VP Definition]

Converting the cost in (3-d) to mass gives about 2.8 × 10²⁸ kg per 1 m³. If this density gravitated directly, a uniform sphere would fall inside its own event horizon the moment its radius exceeded the following value.

$$
R_{\text{crit}}=\sqrt{\frac{3c^2}{8\pi G\rho}}\approx7.6\ \text{cm}
$$

(Here ρ is the mass density 2.8 × 10²⁸ kg/m³.)

A 1 m³ box exceeds this radius. Viewed from outside, it is a black hole; inside, it is an inflating space with a 7.6 cm horizon that expands by a factor of e about every 0.25 nanoseconds. Because the switch-off cost is vacuum-type energy whose pressure is the negative of its energy density, it expands rather than clumping and collapsing. The black hole radius and the inflationary horizon radius follow from the same formula [Reality: false-vacuum bubble].

VP prevents this as follows.

$$
T_{\mu\nu}^{\,\Omega}\not\ni\Delta\rho_H\qquad(\text{switch-off cost is recorded in the VP reservoir ledger and does not enter }T^{\Omega}_{\mu\nu})
$$

- This is an instance of the Ledger Principle (3.2). Inside the domain, only the vacuum energy ρ_vac^Ω chosen by the designator and the actual contents source gravity. The emptied-domain default is ρ_vac^Ω = 0 (selectable when ρ₀ ≤ 0, 3.2).
- Choosing **reclamation** in (4-f) keeps it completely decoupled from gravity throughout. Choosing **release** turns it from that instant into ordinary energy and matter that source gravity. Choosing **tachyon materialization** leaves it as a pressureless gas (1-g) that sources gravity.

---

## 7. ④ Interior Matrix Gluon Equation

### 7.1 Main Equations

$$
F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu-i\,\sigma_g g_s\big[A_\mu,A_\nu\big],\qquad A_\mu=A_\mu^aT^a\tag{4-1}
$$

$$
V_{q\bar q}(r)=-\frac43\frac{\alpha_s}{r}+\tau_s\,r\tag{4-2}
$$

- (4-1): Yang-Mills theory [Reality]. Because of the matrix commutator, **gluons bind to each other as well.**
- (4-2): Cornell potential [Reality]. Because τ_s r grows proportionally with distance, **quarks remain permanently confined inside.** Here α_s and τ_s are the values in the theory with coupling σ_g g_s, matching the real-world values at σ_g = 1 [VP Extension]. When σ_g = 0, both are 0 (4-e). Their values at intermediate settings are determined by the dimming ratio in (12-c).

### 7.2 Supporting Equations

**(4-a) Asymptotic Freedom** [Reality]

$$
\beta(g_s)=\mu_R\frac{dg_s}{d\mu_R}=-\frac{g_s^3}{16\pi^2}\Big(11-\frac23n_f\Big)
$$

For n_f = 6, the parenthesis equals 7 > 0. The interaction is weak at short distances and strong at long distances. It disappears if there are 17 or more quark flavors.

**(4-b) Dimensional Transmutation** [Reality, Assumption H1]

$$
\alpha_s(Q)=\frac{4\pi}{\beta_0\ln\!\big(Q^2/\Lambda_{\text{QCD}}^2\big)},\qquad\Lambda_{\text{QCD}}=Q\,e^{-2\pi/(\beta_0\alpha_s(Q))},\qquad\beta_0=11-\frac23n_f
$$

A single dimensionless number generates a mass scale. About 99% of the weight of matter comes from here.

- Here n_f in β₀ is the number of active quark flavors at that scale. Heavy quarks decouple from the running below their own mass, so on the low-energy side that sets Λ_QCD one has n_f = 3 and β₀ = 9 [Reality]. How much intermediate switch values shift Λ_QCD is given in (12-c).

> [!note] Assumption H1: Yang-Mills Mass Gap
> That gluon theory generates a mass scale greater than 0 is established beyond doubt by experiment and lattice calculations, yet **has not been proven mathematically** (Clay Millennium Prize Problem). VP adopts this as an assumption.

**(4-c) Color Neutrality: Observability Condition** [Reality]

$$
\mathcal{G}^a\lvert\text{phys}\rangle=0\qquad(a=1,\dots,8)
$$

(Here 𝒢^a is the Gauss-law operator of (4-1), carrying the quark color charge with coupling σ_g g_s.) It has the same form as the observability condition (6-3) of ⑥.

**(4-d) String Breaking** [Reality]

$$
\tau_s\,r_b\simeq2m_{\text{eff}}\;\Longrightarrow\;r_b\simeq\frac{2m_{\text{eff}}}{\tau_s}
$$

(Here r_b is the string-breaking distance, and m_eff is the effective mass of the newly created quark.) A quark cannot be isolated even when pulled apart. The moment it is pulled apart, ⑤ creates a new pair. The rest energy of the new pair comes from the VP reservoir, and the energy of the broken string becomes the kinetic energy of the pair. The breaking distance r_b keeps the real-world form (4-d) verbatim [VP Definition]. In reality, the string energy pays for the mass of the new pair.

**(4-e) OFF Result**

$$
\sigma_g=0\;\Rightarrow\;\alpha_s=0,\ \tau_s=0,\ \Lambda_{\text{QCD}}=0\;\Rightarrow\;m_N\to\sum_q m_q
$$

Atomic nuclei dissolve into a quark gas, and about 99% of their weight drops out of their mass. The fate of the missing share is given in (4-f).

**(4-f) Handling of Liberated Energy: Designator's Choice** [VP Definition]

Energy liberated inside a domain is handled in one of three ways according to the choice of the designator holding enforcement authority. In every case, energy conservation inclusive of the ledger (1-c, 3.2) is upheld.

| Handling | Basis | Apparent Effect |
|---|---|---|
| VP reclamation | The VP vacuum is a boundless reservoir (A1). ⑥ returns it to VP | Appears to vanish quietly |
| Release | Energy conservation (1-c) verbatim | Explosion. If σ_on = 0, erupts as kinetic energy of dispersing particles rather than radiation |
| Tachyon materialization | (1-g) | Remains as a pressureless gas |

- The same three modes apply to the energy of what fails to cross a wall (3.3) and to the tension of a withdrawn sheet (14.2).

---

## 8. ⑤ Anterior Spinor Positron Equation

### 8.1 Main Equations

$$
\big(i\gamma^\mu D_\mu-\sigma_Hm\big)\psi=0,\qquad D_\mu=\partial_\mu-iqA_\mu-i\sigma_g g_sA_\mu^aT^a\tag{5-1}
$$

$$
\Gamma_{\text{pair}}\propto\mathcal{E}^2\exp\!\Big(-\pi\frac{\mathcal{E}_c}{\mathcal{E}}\Big),\qquad\mathcal{E}_c=\frac{(\sigma_Hm)^2c^3}{e\hbar}\tag{5-2}
$$

$$
\sum q_{\text{created}}=0\tag{5-3}
$$

- (5-1): Dirac equation [Reality]. A spinor is a mathematical object that returns to its original state only after a 720° rotation.
- (5-2): Schwinger effect [Reality] (number of pairs per unit volume and time in a uniform electric field, 1-loop formula). Here e is the magnitude of the electron charge (for a particle of charge q, replace e → |q|). The real-world critical electric field is about 1.32 × 10¹⁸ V/m (electron, σ_H = 1). [VP Definition] What ⑤ draws from is the VP reservoir (3.2). Even if the VP inside the domain is cleared (6-n), pair production still occurs unchanged. The rest energy of the pair (2σ_H m c²) comes from the VP reservoir, while the kinetic energy gained by the created pair as it is accelerated by the electric field comes from the electric field. Hence the electric field is still depleted, and the safety valve (feedback) of Chapter 4 holds. In the real-world Schwinger effect, the electric field supplies both the rest energy and the kinetic energy of the pair, whereas VP keeps the real-world production-rate form (5-2) and routes only the rest-energy ledger to the VP reservoir (point of divergence from reality).

### 8.2 Supporting Equations

**(5-a) Conserved Charges Carried by the Pair** [Reality]

$$
\Delta q=0,\qquad\Delta B=\Delta L=0,\qquad\textstyle\sum\text{color}=\text{singlet}
$$

- Because the source creating the pair supplies energy and momentum, the sum for the pair is nonzero.
- ΔB = ΔL = 0 holds in processes of ⑤ (in the Standard Model, B and L are separately broken nonperturbatively, while B − L is conserved).
- A pair created from a colorless source is a color singlet (a colored field exchanges color with the pair).

**(5-b) CPT Mirror** [Reality]

$$
m(\bar\psi)=m(\psi),\qquad q(\bar\psi)=-q(\psi)
$$

The created pair consists of mirror images with equal mass and opposite sign. **A created product cannot replace the original**: ⑤ cannot copy an unknown quantum state identically (no-cloning theorem, Theorem 3). What the CPT mirror yields is "if positive, then negative."

**(5-c) Creation Threshold** [Reality]

$$
E\ge2\,\sigma_Hm\,c^2
$$

(Here E is the center-of-mass energy supplied by the pair-creation process. In reality, the electric field (5-2) supplies this energy over the distance 2σ_H m c²/(e𝓔), whereas in VP the VP reservoir supplies the rest energy.)

**(5-d) Vacuum Persistence Probability** [Reality]

$$
P_{\text{vac}}=\big\lvert\langle0_{\text{out}}\vert0_{\text{in}}\rangle\big\rvert^2=\exp\!\Big(-\int d^4x\;2\,\operatorname{Im}\mathcal{L}_{\text{eff}}\Big)
$$

(Natural units ħ = c = 1.) [VP Definition] This formula is used regardless of the VP occupancy inside the domain (6-n). The source from which the pair's rest energy is drawn is the VP reservoir (3.2).

**(5-e) Generalization to an Arbitrary Mediator** [Reality-Inspired]

If a new gauge field F′ is inserted into a domain, everything carrying charge q′ and mass m′ under that field is produced with the same form (in a uniform field-strength background, the exponent is the same, while the prefactor depends on spin and gauge group; natural units ħ = c = 1).

$$
\Gamma'\propto(q'\mathcal{E}')^2\exp\!\Big(-\pi\frac{m'^2}{q'\mathcal{E}'}\Big)
$$

**(5-f) Paradox of Cost-Free Creation** [VP Definition]

$$
\sigma_H=0\;\Rightarrow\;\mathcal{E}_c=0\;\Rightarrow\;\exp(\cdot)=1
$$

Creation becomes cost-free, yet what is created is also massless and disperses at the speed of light.

**(5-g) Filling with Light** [Reality + VP Definition]

At σ_on = 1, creating an isotropic photon field via ⑤ (pairs created by ⑤ annihilate into light) produces a space equally bright in every direction even without objects (14.3).

**(5-h) Fermions on the Lattice: Placed Without Doublers** [Reality, VP Definition]

If the Dirac equation is placed in the simplest way on the spacetime lattice of Axiom A2, solutions in momentum space appear not only at the original point (p = 0) but also at the cell edge (p = π/a). With two points along each of the four directions (three spatial, one Euclidean time), a single particle proliferates into 2⁴ = 16 species. This is fermion doubling [Reality].

- Nielsen-Ninomiya theorem [Reality]: Lattice fermions cannot simultaneously satisfy ① no doublers, ② chiral symmetry in its ordinary form (symmetry under which rotating left-handed and right-handed components separately leaves the physics unchanged), ③ locality, and ④ the correct continuum limit.
- Ginsparg-Wilson relation [Reality]: Rewriting chiral symmetry in a lattice-adapted form allows that symmetry to be preserved exactly on the lattice without doublers.

$$
\gamma_5D+D\gamma_5=a\,D\gamma_5D
$$

- A lattice Dirac operator D satisfying this relation possesses an exact lattice version of chiral symmetry (Lüscher, 1998). Among such operators, Neuberger's overlap operator (with the negative mass parameter ρ of the Wilson operator in 0 < ρ < 2r, where r is the Wilson parameter, in lattice units) has no doublers and returns to ordinary chiral symmetry as a → 0. Because the symmetry is realized differently from what the theorem assumes, there is no contradiction with the Nielsen-Ninomiya theorem (Lüscher, 1998).
- The price is locality. The operator connects not only nearest-neighbor cells but also distant cells. However, its strength decays exponentially with distance, so it remains local whenever the gauge field is sufficiently smooth at the cell scale (Hernández, Jansen & Lüscher, 1998).
- **VP Definition: Fermions in the VP vacuum propagate via a doubler-free operator obeying the Ginsparg-Wilson relation (the overlap operator) (Assumption H17).** Consequently, even in domains with nonzero lattice spacing, there are no doublers. Even though the spacetime lattice is real, each particle occurs only once. The only trace of the lattice with respect to doublers and locality is an exponential tail at the cell-size scale. Corrections to the dispersion relation follow (6-j) (approximate for fermions, 6-n) and are suppressed as (ka)² at wavelengths long compared to the cell size, so they do not appear in macroscopic physics.
- Distance from reality [Reality]: This method is established for theories in which left-handed and right-handed components couple identically, such as the strong force. For chiral gauge theories where only left-handed components couple, such as the weak force, constructions exist for Abelian gauge groups (groups like U(1) where multiplication order does not matter) and to all orders in perturbation theory, whereas a general nonperturbative construction for non-Abelian gauge groups is not yet established (Golterman, 2000; Kaplan, 2024). For the Glashow-Weinberg-Salam model, a construction exists only in the topological sector with zero U(1) magnetic flux (Kadoh & Kikukawa, 2008). VP stipulates that this framework holds for the entire Standard Model (Assumption H17).

---

## 9. ⑥ Ulterior Flow Ghost Equation

### 9.1 Main Equations

$$
\rho_{\text{VP}}(\Lambda)=\big(N_B-N_F\big)\int_0^{\Lambda}\frac{d^3k}{(2\pi)^3}\,\frac{\hbar\omega_k}{2}=\big(N_B-N_F\big)\frac{\hbar c\,\Lambda^4}{16\pi^2}\tag{6-1}
$$

$$
\mu_R\frac{dg_i}{d\mu_R}=\beta_i(g),\qquad\beta_i(g^\ast)=0\tag{6-2}
$$

$$
Q_B^2=0,\qquad Q_B\lvert\text{phys}\rangle=0\tag{6-3}
$$

- (6-1): Zero-point energy. A field behaves like infinitely many springs, and by the uncertainty principle it still oscillates by ½ħω even in its lowest state. **Bosons contribute +, fermions contribute −.** Counting in the Standard Model gives N_B = 28, N_F = 90, and N_B − N_F = −62 (negative), so the counterterm must specify the sign as well. **A cubic (threefold) integral over d³k diverges as Λ⁴.** This results from the infinite number of cells (6-a).
- The coefficient of Λ⁴/16π² is a representative value obtained with a spherical cutoff in continuous space. Counting directly on the cubic lattice of Axiom A2 with the dispersion relation (6-j) multiplies the coefficient by a factor of about 1.9 [Reality Calculation, with continuous time]. The degree of divergence and the sign remain the same.
- (6-2): Renormalization group flow. β is the flow vector ("higher-vector optimization route"), and β = 0 is a fixed point.
- (6-3): Only states annihilated by the BRST charge are observable (for 𝓛_gh = sΨ in covariant gauge and the coupling rules, see the Chapter 3 commentary on the Master Equation, for Θ_Ω > 0).

### 9.2 Supporting Equations

**(6-a) Cubic spacetime lattice** [Reality-Inspired]

$$
\Lambda=\frac{\pi}{a},\qquad N_{\text{site}}=\Big(\frac{L}{a}\Big)^3,\qquad N^{(4)}_{\text{site}}=\Big(\frac{L}{a}\Big)^3\frac{\Delta t}{a},\qquad N_{\text{mode}}(\Lambda)=\frac{L^3\Lambda^3}{6\pi^2}
$$

- Because it is a spacetime lattice, all four momentum components share the same cutoff π/a (in terms of Euclidean momentum).
- N_site is the number of spatial lattice sites at a single instant, and N_site^(4) is the number of spacetime lattice sites including a time interval Δt (in natural units). N_mode is the number of oscillation modes contained in a volume L³ at a single instant. N_mode is counted with the same spherical cutoff (|k| ≤ Λ) as in (6-1). Counting over the entire momentum box of the cubic lattice (|k_i| ≤ π/a) gives a mode count equal to the site count N_site, and the spherical count is π/6 (about 0.52) times that value.
- What "infinite" refers to is the number of cells (particles). The infinite energy is its consequence.

**(6-b) Renormalization condition** [Reality]

$$
\frac{d\,\mathcal{O}_{\text{phys}}}{d\ln a}=0
$$

**(6-c) Continuum limit = approach to a fixed point** [Reality]

$$
\frac{\xi_{\text{corr}}}{a}\to\infty\qquad(g\to g^\ast)
$$

**(6-d) Self-similarity at a fixed point** [Reality]

$$
\big\langle\mathcal{O}(sx)\,\mathcal{O}(0)\big\rangle_{g^\ast}=s^{-2\Delta_{\mathcal{O}}}\big\langle\mathcal{O}(x)\,\mathcal{O}(0)\big\rangle_{g^\ast}
$$

At a fixed point, the shape remains invariant under rescaling by s. VP Interpretation: a fractal is this self-similarity frozen into a geometric form (13.1).

**(6-e) Tension = residual value** [Reality-Inspired]

$$
\tau_\Omega=\lim_{a\to0}\Big[\rho_{\text{VP}}\big(\pi/a\big)-\rho_{\text{ct}}(a)\Big]<\infty
$$

- Subtracting the counterterm from the infinite VP energy leaves a finite residual, which is the spatial tension τ_Ω. This residual is defined with respect to the energy of the VP reservoir (A1). Even when the VPs inside a domain are cleared (6-n), the cleared share is merely transferred back to the reservoir, so τ_Ω does not change; thus even in an emptied domain containing no VPs at all, τ_Ω > 0 and space stands (1-4). Here ρ_VP is the massive generalization of (6-1) given in (6-k). The counterterm ρ_ct cancels all Lorentz-violating pieces completely (Assumption H4), while the Lorentz-invariant logarithmic divergence m⁴ ln a is absorbed by choosing a renormalization scale μ_R. Because the remaining value depends on μ_R, τ_Ω becomes a design value (Assumption H19).
- Because τ_Ω is a vacuum-type contribution, it is **recorded in the ledger** (3.2). It determines only the depth of the tachyon hill (1-4) and the existence permission (1-e), and does not generate curvature.
- The vacuum energy ρ_vac^Ω that generates curvature inside a domain is an integration constant chosen by the designator independently of τ_Ω (3.2; set via the wall charge, Assumption H28). **The emptied-domain default is ρ_vac^Ω = 0 (flat)** (a value selectable when ρ₀ ≤ 0, 3.2). This separation is what allows a domain to remain flat while τ_Ω > 0.
- Without ⑥ there is no counterterm, and the Λ⁴ piece of (6-1) remains uncancelled. Its pressure-to-energy ratio is 1/3 under a continuous-time cutoff and about 0.25 on the A2 lattice (under the definition of ρ_VP^Ω in (6-n)); in either case it is not proportional to g_μν (6-k), so it cannot be sent to the ledger and diverges the curvature in (1-1) as an infinity. **"Without it, space collapses" is precisely this equation.**
- **τ_Ω is a domain design value** [VP Definition, Assumption H19]: a designator chooses the counterterm to set τ_Ω for their own domain. Only the base-space tension τ is a constant of ① (A3, 10.1); for any other domain, τ_Ω is a design value just like ε or ρ_vac^Ω and enters K(𝒫_s) (7-10).
- **Reference value for refined-layer domains**: τ_Ω = Δρ_H / (π√2) ≈ 5.6 × 10⁴⁴ J/m³ ≈ 2.7 × 10⁷ GeV⁴. This is the electroweak scale. Because ③ is a miniature replica of ① (3-a), the two hill heights lie at the same scale. Substituting the Standard Model masses into the m⁴ logarithmic form of (6-k), the renormalization scale μ_R at which the sum equals this value is about 420 GeV (pole masses; degrees of freedom: W 6, Z 3, Higgs 1, quarks 12, charged leptons 4; depending on the mass definition and treatment of the constant term, μ_R is about 200 to 510 GeV) [Reality Calculation]. τ_Ω is a design value fixed in the reference state of the reservoir (masses at σ_H = 1) (Assumption H19).
- **Sign condition**: for τ_Ω > 0 (1-4), the reference scale μ_R must exceed about 180 GeV (same inputs; about 80 to 180 GeV depending on treatment). The sum increases as μ_R grows (dominated by the top quark). Only once μ_R exceeds the top-quark mass (about 173 GeV) does the top-quark contribution turn positive, and at about 180 GeV it overtakes the negative contributions of W, Z, and the Higgs. Below that threshold, the sum is negative [Reality Calculation].
- At this value, even nuclear matter (about 2 × 10³⁴ J/m³) is only about 4 × 10⁻¹¹ times τ_Ω, so ordinary contents cannot disturb the tachyon (1-3).
- **Allowed window: lower end** [Reality Calculation + VP Definition]: even as a design value, τ_Ω cannot be chosen arbitrarily. To keep the hill from inverting, τ_Ω must exceed |𝓛_SM| of any contents admitted into the domain (1-3). Among ordinary matter, nuclear matter is the strongest at about 2 × 10³⁴ J/m³, so allowing an order-of-magnitude margin gives a practical lower bound of about 10³⁵ J/m³. Electric fields are excluded from this criterion because ⑤ screens them by pair production (5-2, under the conditions of 4.1). The switch-off cost Δρ_H of turning off ③ is recorded in the ledger (3.2) and does not enter 𝓛_SM. Thus even though τ_Ω is smaller than Δρ_H (the reference value is about 0.23 times Δρ_H), turning off ③ does not invert the hill.
- **Allowed window: upper end** [Reality Calculation, order-of-magnitude criterion]: walls carry weight (1-i). For a closed wall of radius R (the wall of a bulk domain, a half-kink with tension 𝒯_Ω/2) not to collapse into a black hole under its own weight, the following must hold approximately.

$$
\frac{8\pi G R\,(\mathcal{T}_\Omega/2)}{c^4}<1,\qquad\mathcal{T}_\Omega=\pi\sqrt2\,\tau_\Omega\,a_s
$$

  In a domain with cell size ℓ_P, for R = 1 km this requires wall tension 𝒯_Ω/2 < about 4.8 × 10³⁹ J/m², or τ_Ω < about 1.3 × 10⁷⁴ J/m³. The upper bound is inversely proportional to R. A wall at the reference value remains safe up to R ≈ 2.4 × 10³² m (about 550,000 times the radius of the observable universe).
- **The Planck scale lies outside the window** [Reality Calculation]: choosing τ_Ω at the Planck density (about 4.6 × 10¹¹³ J/m³) gives a bulk wall mass of about 1.9 × 10⁶² kg per m², for which the bound above limits R to about 2.9 × 10⁻³⁷ m, smaller than the Planck length. No domain of any size can be opened.
- **Rationale for the reference value: scale** [Reality-Inspired]: the m⁴ residual left after ⑥ removes the Λ⁴ and m²Λ² pieces and the logarithmic divergence sits at the electroweak scale when μ_R is chosen at the electroweak scale. Varying μ_R from about 180 GeV to 10 TeV sweeps the sum from 0 up to about 4.7 times the reference value (using (6-k) directly with pole masses). The reference value corresponds to μ_R ≈ 420 GeV within this range. Without deliberately twisting the counterterm, τ_Ω naturally lies near this scale.
- **Rationale for the reference value: exact value** [VP Definition]: we set 𝒯_Ω = Δρ_H · ℓ_P so that the sheet tension equals **the cost of switching off ③ in a single cell layer**. Through version 1.7, sheet-cutting was defined by the cost of switching off ③ across a layer of thickness ℓ_P, and version 1.8 inherited this value when replacing the sheet with a kink. The figure of about 10 tons of TNT per m² is calculated directly from this definition. The status of the reference value as a design value (H19) is unchanged; version 1.9 simply recorded its rationale and allowed range.

**(6-f) Ghost cancellation** [Reality]

$$
\underbrace{4}_{A_\mu}-\underbrace{2}_{c,\,\bar c}=\underbrace{2}_{\text{physical}}
$$

- This counting applies to a single vector field and holds where Θ_Ω > 0. The 3-form (Assumption H28) has overlapping gauge symmetries (reducible gauge symmetry) and therefore requires a ghost-of-ghost ladder (two 2-form ghosts, three 1-form ghosts, and four 0-form ghosts); in 4 dimensions, the component count gives 4 − 12 + 12 − 4 = 0, leaving zero locally propagating degrees of freedom, so 4 − 2 = 2 does not apply directly.

**(6-g) Observable space** [Reality]

$$
\mathcal{H}_{\text{phys}}=\frac{\ker Q_B}{\operatorname{im}Q_B}
$$

**(6-h) Unobservable preservation theorem** [Reality-Inspired]

$$
\lvert\chi\rangle\in\mathcal{F}_{\text{full}},\ \big(\lvert\chi\rangle\notin\ker Q_B\ \vee\ \lvert\chi\rangle\in\operatorname{im}Q_B\big)\;\Longrightarrow\;\text{Exist}(\lvert\chi\rangle)\ \wedge\ \neg\,\text{Obs}(\lvert\chi\rangle)
$$

> **What is unobservable is not dispensable. Without it, probability itself fails to hold.**

- This is a statement about states that do not represent physical states, and it holds in a formulation adopting covariant gauge fixing (VP's choice, Assumption H29).
- Point of divergence from reality [Assumption H29]: in reality, ghosts are artifacts attached to a choice of gauge fixing and are absent in axial gauge or in unfixed lattice formulations. VP adopts covariant gauge fixing and treats those ghosts as real (an extension of A1).

(Equation label (6-i) is not used.)

**(6-j) Lattice dispersion relation: Lorentz symmetry breaks below the lattice spacing** [Reality]

$$
\Big(\frac{2}{a}\Big)^2\sinh^2\!\Big(\frac{Ea}{2}\Big)=m^2+\sum_{i=1}^{3}\Big(\frac{2}{a}\Big)^2\sin^2\!\Big(\frac{k_ia}{2}\Big)\;\xrightarrow{\ Ea,\ ka\ll1\ }\;E^2=m^2+\lvert\mathbf k\rvert^2
$$

- This relates the energy E and momentum k of a scalar wave (and likewise a gauge field in covariant gauge) on the spacetime lattice (A2). The spatial directions enter through sin, while the time direction enters through sinh. The energy is the decay exponent of the Euclidean-time correlation function e^(−Et), and replacing the time derivative with a finite difference between cells puts that exponent into the sinh form (Berg & McDargh, 2012).
- A wave on the lattice behaves as in continuous spacetime only when its wavelength is much longer than a spatial cell and its oscillation period is much longer than a temporal cell. Near the cell scale, its propagation speed depends on direction.
- That is, Lorentz symmetry (the principle that the laws of physics are invariant under observer boosts) **breaks below the lattice spacing a and is restored in the continuum limit.** In this respect, the VP lattice matches real lattice field theory.
- On a spatial-only lattice with continuous time, the left-hand side would simply be E². Because VP discretizes time as well, it uses the equation above.

**(6-k) Exact form of the vacuum energy** [Reality]

With a 3D cutoff that truncates spatial momentum at Λ while keeping time continuous, the leading Λ⁴ piece has pressure-to-energy ratio 1/3 (radiation-like), and for a field of mass m the subleading m²Λ² piece has ratio −1/3. Computed with Lorentz-preserving dimensional regularization, the vacuum energy of a single degree of freedom of mass m (one real scalar) is (Koksma & Prokopec, 2011):

$$
\rho_{\text{vac}}=\pm\,\frac{m^4}{64\pi^2}\ln\frac{m^2}{\mu_R^2}\qquad(+\ \text{boson},\ -\ \text{fermion})
$$

A field with n degrees of freedom contributes n times this amount. The additive constant has been absorbed into μ_R (Koksma & Prokopec, Eq. 11).

- VP Interpretation: the Λ⁴ term in (6-1) and the m²Λ² term that appears when mass is present are **pieces generated by lattice breaking of Lorentz symmetry**, and it is precisely these pieces together with the logarithmic divergence m⁴ ln a that the counterterm of ⑥ removes ((6-1) neglects mass and displays only the Λ⁴ term). The pressure-to-energy ratios of these two Lorentz-violating pieces are 1/3 and −1/3 under a continuous-time cutoff, and about 0.25 and −0.50 on the A2 lattice (under the definition of ρ_VP^Ω in (6-n)). In neither case are they proportional to g_μν, so they cannot be moved into the ledger and ⑥ must cancel them (Theorem 1, Assumption H4).
- VP Interpretation: the remaining τ_Ω has the m⁴ logarithmic form above and therefore behaves as a vacuum (pressure = −energy density, i.e., proportional to g_μν). Hence it can serve as tension and, by the Ledger Principle (3.2), generates no curvature.
- Consequence: because masses m depend on σ_H (3-2), **switching off ③ also changes the m⁴ logarithmic piece evaluated inside the domain (while τ_Ω stays unchanged).** The cost in (3-d) is the tree-level portion of this shift, and the cost of switching off ③ is defined to be that portion [VP Definition]. Including the 1-loop logarithmic piece makes the magnitude depend on the renormalization scale μ_R. In a Standard Model estimate with a Higgs mass of about 150 GeV and renormalization scale μ_R ≈ 3 × 10⁻²⁵ GeV, Koksma & Prokopec obtained a total shift magnitude of about 2 × 10⁹ GeV⁴ [Reality]. At that μ_R, this exceeds ten times the tree-level value. At μ_R ≈ 420 GeV, where the reference value of (6-e) is evaluated, the same shift equals −τ_Ω, or about 0.23 times the tree-level value [Reality Calculation]. In either case, the shifted piece is constant throughout the domain and is therefore recorded in the ledger (3.2, 3-h).
- VP Interpretation: because τ_Ω is defined with respect to the VP reservoir (6-e), domain switches do not alter it. Even when switches are turned off, the depth of the tachyon hill (1-4) and the existence permission (1-e) remain unchanged.

**(6-l) Curved lattice: Regge calculus** [Reality]

$$
S_{\text{Regge}}=\frac{1}{8\pi G}\sum_{h}A_h\,\varepsilon_h
$$

- A deficit angle ε_h > 0 corresponds to spherical-type curvature. This action discretizes (1/16πG)∫R√g d⁴x (with ∫R√g corresponding to 2ΣA_hε_h). Under the Landau-Lifshitz convention of Section 0.2, the scalar curvature carries the opposite sign, so this is the same term as −R/(2κ) (κ = 8πG) in the Master Equation.
- Curved spacetime is assembled from small flat 4D pieces (simplices), summing the area A_h times the deficit angle ε_h (the angular shortfall from 2π when the pieces are glued around a hinge) over every hinge h (triangles in 4D) where the pieces meet. The deficit angle is curvature itself.
- Regge calculus was constructed specifically to triangulate 4D general-relativistic spacetime into simplices (Regge, 1961). It fits the VP lattice, which discretizes time as well, directly.
- This equation formalizes the statement of Axiom A2 that each cell is locally a hypercube and curvature resides in how cells are glued together. A single hypercubic cell is subdivided into 4! = 24 four-dimensional simplices for evaluation.

**(6-m) Arrow of flow** [Reality]

$$
c_{\text{UV}}>c_{\text{IR}}\quad(\text{2D } c\text{-theorem, 1986}),\qquad a_{\text{UV}}>a_{\text{IR}}\quad(\text{4D } a\text{-theorem, 2011})
$$

Renormalization group flow is irreversible. VP Interpretation: this irreversibility is **the root of entropy increase**. Whether a domain carries the dimension on which thermodynamics operates, and what value that dimension takes, are fixed by ① (9.3).

**(6-n) Clearing: VP occupancy follows couplings** [VP Definition, Assumptions H5, H10, H22]

$$
\rho_{\text{VP}}^{\Omega}(x)=\sum_{f}\,\nu_f(x)\,g_f\frac{1}{V_\Omega}\sum_{\mathbf k}\pm\frac{\hbar\omega_{f,\mathbf k}}{2}
$$

$$
\nu_\gamma=\sigma_{\text{off}},\qquad\nu_g=\sigma_g,\qquad\nu_H=\sigma_H\,\big(1-b_s\big),\qquad\nu_f=\max\Big(\max_{c\,\in\,C(f)}\sigma_c,\ 1-b_s\Big)\quad(\text{other SM fields})
$$

- ν_f(x) is the local (position-dependent) VP occupancy of field f, g_f is its number of internal and spin degrees of freedom, and V_Ω is the domain volume. The sum over f runs over the Standard Model fields and the graviton (the gravitational-sector 3-form has no propagating degrees of freedom and thus contributes no term to the sum, Assumption H28; the tachyon occupancy ν_T follows a separate rule below). We apply the same dispersion relation (6-j) to all fields, setting ω_{f,k} equal to the lattice energy E from (6-j) divided by ħ [VP Definition]. Gauge fields in covariant gauge share this exact form, while fermions differ; for fermions, this form is taken as an approximation to the dispersion arising from the operator in (5-h). **VPs populate only fields whose couplings are switched on.** Switching off a field with a switch leaves the field intact as a stage while clearing its virtual particles (fields participating in unswitched couplings are cleared only by applying emptying b_s below). Photon VPs follow σ_off, and gluon VPs follow σ_g.
- C(f) is the set of switched couplings (electromagnetic σ_off, strong σ_g) to which field f couples. If C(f) is empty, that maximum term is 0. The weak couplings (g, g′), Yukawa couplings, and Higgs self-coupling have no switches and remain on in every switch configuration, because (3-g) requires the weak couplings to stay active even at σ_H = 0.
- Therefore, VPs of fields coupled through unswitched couplings are not cleared by switches alone. The designator must apply **emptying** b_s = 1 to clear them [VP Definition]. Emptying requires enforcement authority (7-4).
- Applying emptying clears the virtual particles of Z and the neutrinos. The weak couplings remain active, yet no virtual Z particles exist to mediate neutral currents. The virtual particles of W± remain via electromagnetic coupling if σ_off = 1. The W/Z masses in (3-g) arise from the quark condensate and are unaffected.

| Field | Switched couplings C(f) | Occupancy ν_f |
|---|---|---|
| Photon | Own switch | σ_off |
| Gluon | Own switch | σ_g |
| Quarks | Electromagnetic, strong | max(σ_off, σ_g, 1 − b_s) |
| Charged leptons, W± | Electromagnetic | max(σ_off, 1 − b_s) |
| Neutrinos, Z | None | 1 − b_s |
| Higgs | None | σ_H(1 − b_s) |

- At σ_H = 0, the Higgs is a field held at the hill top (3-a), so it has no VPs by the same rule as the tachyon. Hence ν_H carries a factor of σ_H.
- In configurations 3 and 7 (σ_H = 0, σ_g = 1, Chapter 12), quark VPs still survive through the strong coupling (ν = 1) even when emptying is applied. Thus (3-g), in which the quark condensate generates W/Z masses, continues to hold.
- Graviton (the particle mediating gravity) VPs are counted by the same criterion as photons [VP Definition]. For photons, VPs are the force-mediating piece, whereas light propagating on mass shell is contents rather than VPs.

| | Propagating piece (contents) | Force-mediating piece (VP) |
|---|---|---|
| Photon | σ_on | σ_off |
| Graviton | 1 − w_s (free gravitational waves) | Cannot be switched off; present wherever contents exist |

- The force-mediating piece of gravity is tied to matter by the compatibility condition (1-b) and has no switch (1-a). Therefore ν_grav(x) is a local (position-dependent) value: 1 where contents are present and 0 where none exist.
- A domain with Weyl specification (w_s = 1) contains no free gravitational waves. In the emptied-domain default, which also has no contents, ν_grav = 0.
- Tachyon VPs follow enforcement authority [VP Definition]. Enforcement authority (X_s, 10.1) is the authority to hold the tachyon forcibly at the hill top, and inside a held bulk the tachyon field is not populated with VPs (ν_T = 0). For self-standing walls and sheets, ν_T = 1. This ν_T is not a weight on the zero-point share in the upper equation of (6-n), but rather the excitation number above the reset state (for each mode, the ground state of an upright oscillator with the same curvature magnitude, with ω₀ = γ = 1/t_g for the homogeneous mode) (7-12, Assumption H22).
- Viewed via (7-12), ν_T = 0 is the limit of arbitrarily frequent updates [Derivation]. At finite frequency, between successive updates at most sinh²(δt/t_g) virtual particles per mode (the value for the homogeneous mode just before the next update) build up and are then cleared at the next update. At the update frequency of a refined-layer designator, this is indistinguishable from 0.
- Consequently, a bulk domain with all switches off, emptying applied (b_s = 1), Weyl specification enabled (w_s = 1, 1-a), the tachyon held at the top, and no contents contains zero VPs (the central cell of a self-standing sheet has ν_T = 1 and therefore cannot satisfy this condition).
- Basis in reality [Reality-Inspired]: in the Casimir effect, the reduced set of allowed modes between two plates lowers the energy density below that of the exterior vacuum. Clearing is the limit pushing this suppression to all modes.
- Point of divergence from reality [Assumption H10]: in real quantum mechanics, ν = 0 is forbidden by the uncertainty principle. Because VP treats those fluctuations as carried by real virtual particles (A1), removing the particles removes the fluctuations as well.
- What cannot be cleared: ghosts (6-h, a consequence of adopting covariant gauge fixing, Assumption H29). Though unobservable, probability fails without them, so they remain to the very end. Because VPs of switched fields are cleared by switches, VPs of fields with unswitched couplings are cleared by emptying, graviton VPs are absent when there are no contents, and tachyon VPs are cleared by enforcement, **the only virtual-particle entities remaining in a completely emptied domain are unobservable ghosts.** Here ghosts include the ghosts of the 3-form (ghosts of ghosts). The 3-form field has no VPs to clear, and its field strength 𝔈 remains not as virtual particles but as a background value setting ρ_vac^Ω (Assumption H28).

**(6-o) Primitive layer and refined layer: domain layers** [VP Definition, Reality-Inspired, Assumption H12]

Domains other than the base space split into two layers, at the top and bottom of the renormalization group flow. The base space lies outside the layers, and its floor is ℓ_cut = 0.

| | Primitive layer (UV) | Refined layer (IR) |
|---|---|---|
| In the RG | Microscopic bare theory | Macroscopic effective theory |
| Resolution | Below the Planck length (floor ℓ_cut = 0) | Stops at the Planck length (floor ℓ_cut = ℓ_P) |
| Geometry | Self-similar near the fixed point, i.e., fractal (6-d, 13.1) | Smooth (non-fractal) space stripped of distortions |
| Mode of editing | Alters the conditions themselves (hard-coding) | Fine manipulation within fixed conditions |

$$
\ell_{\text{cut}}(\text{prim})=0,\qquad\ell_{\text{cut}}(\text{ref})=\ell_P
$$

$$
\Delta g_{\text{UV}}\;\xrightarrow{\ \text{RG flow}\ }\;\Delta g_{\text{IR}},\qquad\Delta g_{\text{IR}}\;\not\!\!\longrightarrow\;\Delta g_{\text{UV}}
$$

- Primitive-layer edits act on the parameters of the bare theory. Of those changes, the components along relevant and marginal directions flow down to the refined layer (6-p).
- Nothing changed in the refined layer can propagate upward to the primitive layer. The flow is a many-to-one map that discards microscopic details, so refined-layer values do not determine the bare theory (Theorem 9), and the flow cannot run backward (the c-theorem and a-theorem of 6-m). Hence a refined-layer designator cannot edit the primitive layer.
- When the holder of the primitive layer shifts the foundation, refined-layer domains built atop it are displaced along with it.

**(6-p) Universality: primitive editing is large and coarse** [Reality + VP Interpretation]

[Reality] In the renormalization group, most microscopic details wash out along the flow toward the macroscopic scale (irrelevant operators), leaving only a small number of surviving directions. What survives are relevant operators and marginal operators (such as dimensionless couplings in 4 dimensions that run only logarithmically). This is universality.

| | Editing in the primitive layer | Editing in the refined layer |
|---|---|---|
| Changes along irrelevant directions (microscopic details) | Washed out along the flow → no fine manipulation | Remain in place → fine manipulation possible |
| Changes along relevant or marginal directions | Conditions across the entire refined layer shift at once → sweeping condition editing | Cannot propagate up to the primitive layer |
| Intermediate switch values | Cannot be set; only 0, unchanged, or infinity reach the refined layer (Theorem 12) | Can be set (12.1) |

The only traces that primitive-layer edits leave in the refined layer are these few relevant and marginal directions. These directions are called **channels** (7-9).

**(6-q) Connections**: ⑥ → ① (τ_Ω, 3.2), ② ↔ ⑥ (unphysical photon components, 2-b, 6-f), ③ → ⑥ (masses alter the residual value, 6-k), ⑥ → ④ (asymptotic freedom, 4-a), ⑥ ↔ ④ (observability conditions share the same form, 4-c, 6-3), ⑥ → ⑤ (VP energy, 6-1; vacuum persistence probability, 5-d), ⑥ → thermodynamics (irreversibility, 6-m), ⑦ → ⑥ (lattice spacing a), ⑥ → domain layers (6-o, 6-p).

### 9.3 Thermodynamic Dimension

The thermodynamic dimension spans two divisions. What takes place along that dimension, namely the irreversibility of entropy increase, comes from the flow of ⑥ (6-m). Whether a domain includes that dimension (δ_S) and the value of the dimension (ε) belong to spatial geometry and are fixed by ① (S-1, S-3). This section is placed under ⑥ on account of the former.

**(S-1) Definition** [VP Definition]

$$
d_S=4-\varepsilon,\qquad 0<\varepsilon<1
$$

ε is a domain design constant. It is set for each domain by ①, and its value in the base space is a random real number chosen by the Prime Designator (A3).

**(S-2) Basis in reality** [Reality]

Properties of phase transitions are computed in dimension d = 4 − ε and then extrapolated to ε = 1 to obtain 3D values. This is the Wilson-Fisher ε expansion (1972). For the Ising model critical exponent ν_c:

$$
\nu_c=\frac12+\frac{\varepsilon}{12}+O(\varepsilon^2)\;\xrightarrow{\ \varepsilon=1\ }\;\approx0.58\qquad(\text{3D actual value }\approx0.63)
$$

Real calculations take ε = 1 at the end to arrive at 3 dimensions. VP Interpretation: the VP thermodynamic dimension stays along that path. The endpoint ε = 1 is a limit excluded by A5, and the base-space ε lies extremely close to that limit (Theorem 8).

The 4 in the Wilson-Fisher expansion is the upper critical dimension (the spatial dimension above which mean-field theory becomes exact). Reading it as 4D spacetime is a VP Interpretation.

> **Real physicists pass through dimensions between 3 and 4 to understand 3D thermodynamics. VP physics treats that path itself as a real dimension.** [VP Interpretation]

**Thermal circle** [Reality + Reality Calculation]: quantum field theory for a system at temperature T is formulated by compactifying Euclidean time into a circle of circumference ħ/(k_BT) (the Matsubara formalism). As a length, this is ħc/(k_BT), about 7.6 μm at 300 K. Computing the dimension experienced by a diffusing particle (the spectral dimension) on 3D space × a circle yields the following flow:

| Probe scale² / circle circumference² | Spectral dimension |
|---|---|
| 0.01 | 4.00 |
| 0.03 | 3.99 |
| 0.1 | 3.29 |
| 1 | 3.00 |

Here probe scale² is the diffusion time σ (in the heat kernel e^{σΔ}), and the spectral dimension is extracted from the return probability P(σ) as −2 d ln P/d ln σ.

> **Heat genuinely operates between 3 and 4 dimensions.** [VP Interpretation]

The remarks below are VP Interpretation.

- d_S = 4 − ε can be read as "3 spatial dimensions + the degree to which compactified Euclidean time is visible." In reality, everyday scales at room temperature (300 K) are far larger than 7.6 μm, so this dimension sticks close to 3. Because the circumference is inversely proportional to temperature, this reading pertains to near-room-temperature regimes. VP freezes this flow into a single constant ε per domain, and the base-space ε is close to 1 because that is the value chosen by the Prime Designator (Theorem 8).
- VP Interpretation: δ_S = 0 means that no thermal circle is installed in the domain at all. In reality, the limit in which the circle grows infinitely large is T = 0 (toward ε → 0 in the thermal-circle reading above), and δ_S = 0 is distinct from that limit. Without the circle, temperature is undefined.
- We keep ε as a domain design constant as above (H9). The thermal circle is a real-world example pointing in this direction.

**(S-3) Inclusion** [VP Definition]

Whether the thermodynamic dimension is included, δ_S ∈ {0, 1}, belongs to spatial geometry and is therefore assigned to ①. It is independent of the switches.

| Space | δ_S |
|---|---|
| Base space | 1 |
| Emptied-domain default | 0 |
| Extended space (14.4) | 1 |

**(S-4) Consequence of δ_S = 0: freezing** [Reality, VP Interpretation, Assumption H27]

In this section, S_th denotes the thermodynamic entropy accumulated as heat in the domain (counted separately from the fine-grained entropy below).

$$
\delta_S=0\;\Longrightarrow\;\frac{dS_{\text{th}}}{dt}\ \text{undefined}\;\Longrightarrow\;\text{irreversible processes halted}
$$

- At δ_S = 0, the entropy capacity is 0 (S-6). The domain has no room for microstates to branch out further. No new **correlations** between particles (the part whereby one particle's state depends on another's; entanglement in quantum mechanics) can be generated. Real thermalization and diffusion are processes in which collisions build up correlations and entropy increases as those correlations drop out of the single-particle description [Reality].
- **Mean-field rule** [Reality-Inspired + VP Definition, Assumption H27]: at δ_S = 0, contents evolve solely under the **mean field** (each particle feels only the average field generated by all remaining particles). In the classical limit, this is the Vlasov equation (the collisionless Boltzmann equation):

$$
\frac{\partial f}{\partial t}+\mathbf v\cdot\nabla_{\mathbf x}f-\nabla_{\mathbf x}V[f]\cdot\nabla_{\mathbf p}f=\delta_S\,I_{\text{coll}}[f]
$$

  Here f(x, p, t) is the particle distribution in phase space (the joint space of position and momentum), V[f] is the mean potential generated by the distribution f itself, and I_coll is the collision integral. Only the right-hand side increases entropy (Boltzmann's H-theorem) [Reality]. Quantum mechanically, it is the time-dependent Hartree-Fock (TDHF) equation for the single-particle density matrix ρ̂ (normalized as Tr ρ̂ = N):

$$
i\hbar\,\frac{\partial\hat\rho}{\partial t}=\big[h_{\text{HF}}[\hat\rho],\,\hat\rho\big]+\delta_S\,i\hbar\,I_{\text{coll}}[\hat\rho]
$$

  Here h_HF is the single-particle Hamiltonian adding the exchange term (the contribution by which identical fermions avoid the same state) to the mean field. The second term on the right-hand side is the collision term arising as correlations accumulate. For δ_S = 1, this term is active and ordinary many-body dynamics occur (with extended TDHF and the Boltzmann equation as approximations) [Reality]; for δ_S = 0, it shuts off. An uncorrelated state (a Slater determinant, the simplest state holding multiple fermions without correlations) remains uncorrelated under TDHF [Reality]. H27 uses only particle-number-conserving TDHF [VP Definition]. A many-body state incorporated into the domain retains whatever correlations it brought in, while the generator of time evolution is replaced solely by the sum of single-particle mean-field operators h_HF[ρ̂]. Because this is single-particle unitary evolution, both the many-body entropy and the single-particle occupation numbers are conserved, and no new correlations are created [Derivation]. Pairing correlations (superconductivity, condensates) freeze as brought in, but because pairing interactions do not operate, they cannot form anew or recover.
- **The quantum description is the baseline** [Reality]: there are two reasons. First, matter avoids collapse and occupies finite volume thanks to the Pauli exclusion principle (Dyson & Lenard, 1967). The classical Vlasov equation lacks this principle and cannot guarantee the stability of matter. In TDHF with the exchange term, atoms as well as most molecules and crystals held by covalent or ionic bonds remain stable within the mean field. Bonds arising solely from correlations, such as dispersion forces (van der Waals attraction), are absent from the mean field [Reality]. Second, treating classical particles as point particles makes the Vlasov-form equation identical to the exact equations of motion (the Klimontovich equation), erasing the boundary between mean field and collisions. The Vlasov equation is a limit applicable to dilute, hot gases.
- **The same rule holds for 2 particles or 10²³**: particles deflect coherently off each other's mean field without splitting into multiple outgoing channels that leave correlations behind. Hence there is no separate threshold asking "how many particles are needed for thermal motion."
- With no room for entropy to increase, irreversible processes (heat spreading, completion of chemical reactions, mixing) cannot occur. An intruder **freezes.** Not because the temperature drops, but because not a single irreversible change can take place.
- **Form remains** [Reality + VP Interpretation]: bonds and crystal structures sustained by the mean field and exchange term survive. Structures bound solely by dispersion forces (noble-gas solids, interlayer graphite, nonpolar molecular crystals) disperse at δ_S = 0 (a consequence of Assumption H27). As long as the switches are on, a living organism freezes intact in place (Assumption H30; in real TDHF this is not guaranteed because dispersion-force contributions to base stacking, membranes, and protein core packing are missing, marking a point of divergence from reality).
- **No approach to thermal equilibrium** [VP Interpretation]: collisional redistribution and mixing of energy (thermalization) switches off. Even when a hot region and a cold region are in contact, they do not equilibrate.
- **Energy propagates only coherently** [Reality + VP Interpretation]: ballistically streaming particles and collective waves sustained by the mean field (sound in solids, plasma oscillations) propagate coherently. Short-wavelength collective waves can still transfer energy coherently to particles and attenuate without collisions (Landau damping, which is reversible) [Reality]. Ordinary sound in gases requires collisions to establish local equilibrium and therefore disperses rather than propagating at δ_S = 0 (VP Interpretation). There is no heat conduction or diffusion spreading by random scattering. This is what "heat spreading halts" means.
- **Reactions cannot complete** [Reality + VP Interpretation]: when two molecules meet and bind, the released binding energy remains trapped as excitation within the product. In reality, a third body or the environment must carry that energy away as heat for the product to stabilize (three-body recombination in a gas is an example) [Reality]. At δ_S = 0, that energy transfers only into coherent excitations rather than dissipating as heat, so it can return and dissociate the product again. This is why metabolism halts.
- **Spreading is reversible** [Reality]: stretching and filamentation of a distribution in phase space (phase mixing) is mean-field motion. Viewed coarse-grained it appears smeared out, yet all information remains intact. Plasma echoes (where a damped wave spontaneously re-emerges after a second excitation) provide the evidence (Gould, O'Neil & Malmberg, 1967; experiment, 1968).
- **Fine-grained entropy is conserved** [Reality]: the Vlasov equation conserves the integral ∫C(f) d³x d³p for any function C(f) of the distribution (Casimir invariants), and −∫ f ln f is one of them. TDHF likewise conserves the eigenvalues (occupation numbers) of ρ̂ and thus conserves the fermionic single-particle entropy −Tr[ρ̂ ln ρ̂ + (1 − ρ̂) ln(1 − ρ̂)] (and likewise −Tr ρ̂ ln ρ̂). VP Interpretation: whatever entropy is brought in freezes on the contents, neither increasing nor spreading into the domain.
- **Thought also halts** [Reality + VP Interpretation]: by Landauer's principle, erasing 1 bit of information requires a minimum dissipation of heat:

$$
E_{\min}=k_BT\ln2\quad(\text{per 1 bit erased})
$$

  At δ_S = 0 there is no temperature, so T in this formula cannot be invoked. What blocks erasure here is not the energy cost itself, but the absence of any sink into which the erased bit's entropy k_B ln 2 can be dumped (zero capacity in S-6). Inside the local device below, δ_S = 1, so T exists and the formula holds. Without overwriting memory, thought cannot continue. VP Interpretation: every living organism operating by irreversible chemistry stops without exception. Only a reversible circuit computing without erasure can continue computing as long as blank memory remains [Reality: Bennett, 1973].

- Reversible motions (inertial motion, orbital motion, and the dispersal of particles unbound by switching off couplings, Chapter 12 Table A) are all mean-field motions and therefore still occur at δ_S = 0. Such dispersal is reversible spreading ("Spreading is reversible" above).
- **Local thermodynamic maintenance device** [VP Definition]: for a living being to function inside a δ_S = 0 domain, it requires a device that locally holds the thermodynamic dimension around its body alone. Because the device must continually sustain that dimension against the domain's enforcement of δ_S = 0, power is continuously drained. By Landauer's principle, all thought and metabolism are paid out of the device's power supply. The device is a small domain (δ_S = 1) held by enforcement authority. Its power is drawn from the body's contents (it does not use the ledger transaction channel of Assumption H15). The heat of erased bits accumulates inside the device and warms the body, imposing a finite operational lifetime on the device (the same mechanism as heat accumulation in Chapter 12).

**(S-5) Entropy-dependent phenomena** [VP Interpretation]

Negentropy (processes that lower entropy), cooling toward absolute zero, and every process premised on entropy increase operate on the thermodynamic dimension. In a δ_S = 0 domain, the conditions for them to operate do not exist. Already paired states such as superconductivity and condensates merely freeze as brought in, without forming anew or recovering (S-4).

**(S-6) Spatial cells and thermal slots are counted with different dimensions** [VP Definition]

$$
N_\Omega^{(\text{space})}=\Big(\frac{R_s}{a_s}\Big)^{D_s},\qquad N_\Omega^{(\text{th})}=\delta_S\Big(\frac{R_s}{a_s}\Big)^{d_S}
$$

- The number of spatial cells is counted with the spatial dimension D_s (3 in the base space) (7-3).
- The entropy capacity is counted with the thermodynamic dimension d_S. Each doubling of R/a multiplies it by 2^(4−ε), i.e., between 8-fold and 16-fold.
- At δ_S = 0, the entropy capacity is 0. This is the freezing of (S-4). Zero capacity means the domain has no slots to receive new entropy. Entropy brought in remains frozen on the single-particle state of the contents (mean-field rule of S-4) and does not spread into the domain's slots.
- Capacity differs from actual entropy [Reality + VP Definition]: (S-6) counts the number of slots available to hold heat, namely an **upper bound**. Because d_S > 3, capacity grows faster than volume (super-extensive), whereas the entropy actually accumulated scales with volume as in ordinary thermodynamics (extensive), and in real physics it is conjectured that the entropy of any region cannot exceed the Bekenstein-Hawking value proportional to its boundary area (the holographic principle; covariant formulation in Bousso, 1999; see 7-10 for a horizon example). The excess capacity remains unfilled empty slots. Hence base-space thermodynamics matches reality (Theorem 8).

---

## 10. ⑦ Idea of Cognition

> Principle: **"The extent of the domain designated by one who comprehends this"**
> ⑦ is an **equation of equations** (a meta-equation) taking ①–⑥ as its variables.

### 10.1 Definitions

| Symbol | Definition | Tag |
|---|---|---|
| M_s | Internal model of designator s | VP Definition |
| C_i | Constant bundle of Division i (①–⑥) (A3) | VP Definition |
| n_i(s) ≡ I(M_s ; C_i) | **Comprehension.** Number of leading bits of C_i determined by M_s. Shares the same framework as mutual information measured via algorithmic information (measured with the same K as in 7-6) | Reality-Inspired |
| δ_i(s) ≡ 2^(−n_i(s)) | **Comprehension error** (relative error when normalizing a constant to significand form in [1, 2)) | VP Definition |
| X_s ∈ {0, 1} | **Enforcement authority.** Whether one can forcibly hold the tachyon at the hilltop in that space | VP Definition |
| w_s, b_s ∈ {0, 1} | **Weyl specification and emptying.** Whether the free Weyl part of the domain is fixed by the tachyon (1-a), and whether one clears the VP of fields coupled without switches (6-n). Requires enforcement authority (7-4) | VP Definition |
| 𝒫_s(x, k, t) ∈ {0, 1} | **Cognition predicate.** Whether a point in phase space is cognized as "my domain" at time t | VP Definition |
| L_s ∈ {prim, ref} | **Layer** (6-o) | VP Definition |
| D_s | **Domain dimension.** Box-counting dimension | Reality-Inspired |
| χ_s^(j) ∈ {0, 1} | **Countering authority.** Authority to cancel in the refined layer an edit descending through primitive-layer channel j | VP Definition |
| Λ_s(t), Λ_s^max | **Cognitive load and cognitive capacity** (7-10) | VP Definition |
| K_hold(s) | **Constant-holding term.** Description length of the constants held by the designator by its own conception (7-10) | VP Definition |

**Constants by Division** [VP Definition]

| Division | Constants C_i | Observable inside the domain? |
|---|---|---|
| ① | Base-space tension τ, base-space ε, floor value ρ₀, Weyl coupling ξ | No. τ resides in the ledger (3.2), base-space ε is observationally indistinguishable from 1 (Theorem 8), ρ₀ is measured only in combination with ½𝔈² as dark energy (3.2), and ξ does not operate in the base space without Weyl specification |
| ② | Charge e | Yes |
| ③ | μ, λ, Yukawa couplings | Yes |
| ④ | g_s | Yes |
| ⑤ | No constants of its own. Inherits the constants of ②, ③, and ④ | Yes |
| ⑥ | Base-space counterterms, fixed point g* | No |

- κ = 8πG is not placed in any division's C_i. It is the conversion factor linking contents and curvature, and is measured inside the domain.
- Design values of other domains (τ_Ω, ε, ρ_vac^Ω, wall charge q_Ω, settings) are not constants. They enter K(𝒫_s) (7-10). The base-space ε is a constant of ① (9.3).
- Since C_5 does not exist, n₅ is not measured by the mutual information I above, but is defined separately as the degree to which one knows the constants of ②, ③, and ④ well enough to use them for creation.

| | Question asked |
|---|---|
| Comprehension | How accurately one knows the principle |
| Cognition | Whether one maintains a domain |
| Enforcement | Whether one has the power to enforce it at that site |

### 10.2 Equations

**(7-1) Designation equation**

$$
\Omega_s(t)=\big\{(x,k)\ \big\vert\ \mathcal{P}_s(x,k,t)=1\big\}
$$

The spacetime region obtained by projecting this set onto x and collecting across times t is the integration range Ω of the master equation. The range of k denotes the resolution (7-2).

**(7-2) Range equation**

$$
\lvert x-x_s\rvert\le R_s,\qquad\lvert k\rvert\le\frac{\pi}{a_s};\qquad R_s=\ell_{\text{VP}}\Big(\frac{1}{\delta_1}-1\Big),\qquad a_s=\max\!\Big[\ell_{\text{cut}}(L_s),\ \frac{a_{\text{VP}}}{\dfrac{1}{\delta_6}-1}\Big]
$$

The spatial extent is set by how much one knows of ①, and the resolution by how much one knows of ⑥; the resolution never drops below the floor of the layer on which the designator stands (6-o). The fundamental length unit is fixed to **ℓ_VP = a_VP = ℓ_P (the Planck length)** [VP Definition, Assumption H11]. Knowing 1 bit of ① gives a radius of one Planck length; knowing 1 bit of ⑥ gives a cell of one Planck length. Derivation [VP Definition, Assumption H6]: knowing the constants of ① with relative error δ₁ misidentifies the top of the tachyon hill by that amount. This discrepancy accumulates in proportion to distance so that the support factor Θ departs from 1, and since the domain remains consistent only before the discrepancy exceeds one cell, δ₁(R_s/ℓ_VP + 1) ≤ 1. Knowing the constants of ⑥ with relative error δ₆ causes the cancellation to misfire by that amount in each cell obtained by dividing one Planck length into cells of size a_s, and this discrepancy is taken to accumulate in proportion to the cell count a_VP/a_s (Assumption H6). Hence δ₆(a_VP/a_s + 1) ≤ 1. When n₆ = 0, δ₆ = 1, making the denominator of a_s zero; in this case one reads a_s = ∞. Since there is not even a single cell, N = 0 (7-3). The first inequality is why the default shape of a domain is a sphere. Because the lattice is a spacetime lattice (A2, Assumption H16), a time cell has the same spacing as a spatial cell. The time cell of a domain with resolution a_s is a_s/c, and for n₆ ≥ 1 in the refined layer it is the Planck time t_P = ℓ_P/c ≈ 5.39 × 10⁻⁴⁴ s.

**(7-3) Cubic law**

$$
N_\Omega(s)=\Big(\frac{R_s}{a_s}\Big)^{D_s}=N_{\text{VP}}\big(2^{n_1}-1\big)^{D_s}\big(2^{n_6}-1\big)^{D_s}\quad(\text{before resolution hits the layer floor: primitive layer, or refined layer with }n_6<1)\;\approx\;N_{\text{VP}}\cdot2^{\,D_s(n_1+n_6)}\quad(n_1,\,n_6\gg1)
$$

- N_VP = 1 (7-2). The exponent D_s is the dimension of the domain. Because the number of boxes of size a needed to cover a set scales as (R/a)^D (the exponent as a → 0) by the definition of box-counting dimension, this holds identically for fractals as well [Reality]. (7-3) absorbs the geometric coefficient into N_VP and sets it to 1 [VP Definition].
- **When comprehension is sufficiently large, in a 3D domain each additional bit of comprehension multiplies the cell count by 8 (2³).** This is the cubic law.
- The approximation error is about D·2^(−n) per factor. In 3D with n = 10, this is about 0.3% per factor, and for n₁ = n₆ = 10, about 0.6%.
- If either ① or ⑥ is completely unknown, N = 0. This criterion is independent of D.
- Once the resolution hits the layer floor, the n₆ factor saturates and N = (R_s/ℓ_cut)^D. In the refined layer ℓ_cut = a_VP = ℓ_P, so whenever n₆ ≥ 1 one has a_VP/(2^n₆ − 1) ≤ ℓ_P and the resolution always hits the floor (7-2). Consequently, **for a 3D refined-layer domain, the factor of 8 per bit of comprehension comes solely from n₁.** In the refined layer, comprehension of ⑥ beyond 1 bit does not increase the cell count further.
- N_Ω is the cell count of a spatial slice of the domain at a single instant. Time cells are not counted (A2).

**(7-4) Authority equation**

$$
\text{Ctrl}(\sigma_j)\iff n_j(s)\ge1\ \wedge\ X_s=1\quad(j=2,3,4),\qquad\delta_5(s)=2^{-n_5(s)}
$$

$$
\text{Ctrl}(\delta_S),\ \text{Ctrl}(w_s)\iff n_1(s)\ge1\ \wedge\ X_s=1,\qquad\text{Ctrl}(b_s)\iff n_6(s)\ge1\ \wedge\ X_s=1
$$

To alter the switches of ②, ③, and ④ (σ_2 denotes σ_on and σ_off, σ_3 denotes σ_H, and σ_4 denotes σ_g), one must comprehend the corresponding division by at least 1 bit and hold enforcement authority; to alter the thermodynamic dimension (δ_S, 9.3) and Weyl specification (w_s, 1-a), which govern the geometry of space, one needs at least 1 bit of ① and enforcement authority; to alter emptying (b_s, 6-n), which acts on VP, one needs at least 1 bit of ⑥ and enforcement authority. δ₅ is the creation precision of ⑤. The full set of operations of Division ⑦ includes not only switches, emptying, and Weyl specification, but also the setting and release of domains (10.3), the choice between energy reclamation and release handling (4-f), and the like (3.2).

**(7-5) Maintenance equation**

$$
\text{Exist}(\Omega,t)\iff\exists\,s:\ \mathcal{P}_s(\cdot,\cdot,t)\not\equiv0\ \text{on }\Omega\ \ \wedge\ \ \big[\,\text{the bulk of }\Omega\text{ is held by an agent with }X=1\,\big]
$$

- A domain exists only while someone cognizes it.
- Maintenance requires no comprehension (n). Hence the one who designates (the designer) and the one who maintains the domain (the maintainer) may differ.
- **Bulk and walls are distinguished** [VP Definition, Assumption H21]: a region with volume (a bulk) is a site where the tachyon sits at the hilltop, so a designator with enforcement authority must hold it, and the wall enclosing the bulk (a half-kink) is held along with the bulk. For a sheet, cognition fixes the edge and crease lines as boundary conditions and prevents unraveling, so in the equilibrium shape set by that boundary (flat when the boundary lies in a single plane) it stands on cognition alone (Assumption H31). A sheet bent away from that shape must be held while used in its bent configuration (14.7). However, a charged infinite sheet moves unless held whenever the ρ_vac difference across its two sides is nonzero (3.2, Assumption H28). A self-standing sheet has ν_T = 1 (6-n).
- Corollary: even a designator without enforcement authority (X = 0) can maintain a domain composed solely of sheets in their equilibrium shape (Assumption H31). The Menger sponge domain in the primitive layer is an instance of this (13.3, Assumption H31).

**(7-6) Limit theorem** [Reality-Inspired]

$$
n_i^{\text{own}}(s)\le K(M_s)+c_K\;\Longrightarrow\;R_s<\infty,\quad a_s>0
$$

Chaitin's incompleteness theorem. **A domain designated by a finite mind using self-comprehension alone is finite no matter how large, and retains a lattice no matter how smooth.** This upper bound applies to self-comprehension (n^own) (c_K is a constant depending on the choice of machine). Comprehension received by accessing the one who set the constants follows (7-6″).

**(7-6″) Oracle access: received comprehension has no upper bound** [VP Definition, Reality-Inspired, Assumption H8]

$$
n_i^{\text{lent}}(s)=I\big(M_s^{\mathfrak{A}};C_i\big)\ \ \text{(no upper bound, no decay)}\qquad\Longleftarrow\qquad\exists\,\mathfrak{A}
$$

- M_s^𝔄 is the internal model of a designator with the Prime Designator attached as an oracle. Since the constants are computable relative to the Prime Designator (7-7), a designator accessing that oracle can receive as many bits as needed [Reality-Inspired: relative computability].
- Hence the domain radius of such a designator has no upper bound. The resolution is set by the layer (6-o), and the actually deployed extent is set by cognition (7-10).
- Received comprehension does not diminish. It is cut off only when the source disappears.

**(7-6′) Inaccessibility theorem** [VP Definition]

$$
C_1,\,C_6\notin\mathcal{H}_{\text{phys}}(\Omega)\quad\Longrightarrow\quad\text{no observation inside the domain increases }n_1,\,n_6
$$

Here ℋ_phys(Ω) is the space of states observable inside the domain Ω, and C_1, C_6 ∉ ℋ_phys(Ω) means that C_1 and C_6 do not appear in the value of any observable. The constants of ① and ⑥ belong to the side that establishes the domain and are therefore not observed inside the domain (A4). Being random real numbers, they cannot be derived by calculation either (A3). **No matter how high one's intelligence, one cannot learn ① and ⑥ from inside a domain.** The only remaining path is to receive them from the one who set the constants.

- On the side of ① and ⑥, the only quantities measurable inside a domain are that domain's design values. Even measuring the tension of a refined-layer designator's sheet yields only the τ_Ω chosen by the refined-layer designator; the base-space τ resides in the ledger and escapes every measurement.

**(7-7) Proof of the infinite system** [VP Definition, Reality-Inspired, Assumption H18]

$$
C_i\equiv\mathfrak{A}(i)\;\Longrightarrow\;C_i\ \text{is computable relative to}\ \mathfrak{A}\;\Longrightarrow\;n_i(\mathfrak{A})=\infty
$$

$$
\Longrightarrow\;\delta_i(\mathfrak{A})=0\;\Longrightarrow\;R_{\mathfrak{A}}=\infty,\quad a_{\mathfrak{A}}=\ell_{\text{cut}}(\mathfrak{A})=0\;\Longrightarrow\;N_\Omega(\mathfrak{A})=\infty\qquad\blacksquare
$$

The Prime Designator does not discover the constants; rather, the constants are themselves the Prime Designator's conception (a → 0 holds under Assumption H18 together with the base space lying outside the layers with floor ℓ_cut = 0, 6-o). (7-7) follows immediately from the definition taking the Prime Designator as the oracle for the constants. Since a general random real number may fail to be computable even with a halting-problem oracle, the Prime Designator carries the constants themselves as its oracle. Example: Chaitin's constant has the same Turing degree as the halting problem and is therefore computable given a halting-problem oracle. The premise that the halting problem cannot be solved without an oracle is machine-verified in Appendix G.

> **Designating an infinite domain does not require infinite computation. One need only stand in the place where the constants are set.**

Knowing with finitely many bits is the **shadow**; holding the archetype with infinitely many bits is the **Idea**. Side interpretation: the cosmological constant problem of reality is not a problem in VP. The calculated vacuum energy (τ_Ω and the constant part) resides in the ledger. The vacuum energy that produces curvature in the base space is the sum of the bare vacuum energy ρ₀ and the 3-form contribution ½𝔈² (the 3-form contribution does not enter the ledger, Assumption H28), and that sum is the integration constant chosen by the Prime Designator (3.2). Why that value is so small is not a question of calculation, but of conception. In unimodular gravity in reality, setting this value by hand leaves a problem; in VP, that hand is the Prime Designator.

**(7-8) Higher Oracle** [Reality-Inspired]

$$
K(\mathfrak{A}\mid\mathfrak{B})=O(1)\qquad(\mathfrak{A}\text{ is computable relative to }\mathfrak{B})
$$

By the Turing jump, for every oracle there exists a stronger oracle (0′ < 0″ < ⋯) [Reality]. Even the infinity of the Prime Designator is a single finite description to the Higher Designator. To confront the Prime Designator means to encompass the Prime Designator's infinity within one's own description without borrowing it (7-11). Drawing on it through an oracle (7-6″) is borrowing. Since only the one who conceived the Prime Designator holds that description from the outset, **only the Higher Designator can confront the Prime Designator** [VP Definition].

**(7-9) Conflict equation** [VP Definition]

Authority over an overlapping region is determined in three stages.

**Stage 1: Within the same layer, enforcement authority decides**

$$
\text{Dom}(\Omega_s\cap\Omega_t)=\begin{cases}s&X_s=1,\ X_t=0\\t&X_s=0,\ X_t=1\\\text{stalemate}&X_s=X_t=1\\\text{no authority}&X_s=X_t=0\end{cases}\qquad(L_s=L_t)
$$

By (7-4), when X_s = X_t = 0, neither side can alter the settings of the overlapping region, and the settings of both domains remain overlapping [VP Definition].

**Stage 2: Across different layers, the primitive layer descends** (6-o)

A refined-layer designator cannot block an edit descending from the primitive layer within the primitive layer itself. All it can do is **cancel it with counterterms** in the refined layer. Counterterms are the very mechanism that erased infinities in ⑥ (6-e).

$$
\Delta_j^{\text{res}}=\big(1-\chi_s^{(j)}\big)\,\Delta g_j\;+\;\chi_s^{(j)}\,\eta_s,\qquad\eta_s\sim\ell_{\text{cut}}(L_s)\text{-scale cancellation error}
$$

- Δg_j: condition edit descending through channel j from the primitive layer. The channels are the relevant directions and marginal directions of (6-p).
- Without countering authority, the edit remains intact and the floor of the refined layer is pushed back. It is a pure override by authority.
- With countering authority, only the cancellation error η_s remains. For a designator operating at Planck precision, η is extremely small.

**Stage 3: Sufficient cognition must remain to sustain the cancellation**

$$
\Lambda_s^{\text{stalemate}}(t)=\Lambda_s^{\text{dom}}(t)+\sum_j\chi_s^{(j)}\,K\big(\Delta g_j\big)\,f_j\;\le\;\Lambda_s^{\max}
$$

If the load exceeds capacity, the cancellation breaks down and the situation reduces to having no countering authority.

| Situation | Outcome |
|---|---|
| Even a single channel lacks countering authority | Refined-layer domain gives way → primitive-layer advantage |
| Countering authority in all channels + sufficient cognitive margin | Stalemate locks in the refined layer |
| Once locked in the refined layer | The side capable of fine manipulation holds the advantage. A primitive-layer designator cannot perform fine manipulation (6-p) |

> **Layer sets the advantage, countering authority sets the standing to resist, and cognitive margin sets the duration one can hold out.**

**(7-10) Cognitive load equation** [VP Definition, Reality-Inspired]

$$
\Lambda_s(t)\;\approx\;\Big[K\big(\mathcal{P}_s(\cdot,\cdot,t)\big)+K_{\text{hold}}(s)\Big]\times f_s,\qquad\text{holding condition: }\ \Lambda_s(t)\le\Lambda_s^{\max}
$$

- Measured not by cell count, but by the **information needed to describe** the held domain (Kolmogorov complexity) × the re-holding frequency. Parts compressible by a rule are cheap; only incompressible exceptions are expensive.
- f_s: the frequency at which one must re-hold. Because the contents inside a domain change continually, gripping once does not suffice. In a bulk domain, the refresh that returns the tachyon to the hilltop sets the floor of this frequency (7-12).
- K_hold(s) is the description length of the constants the designator **holds by its own conception** [VP Definition]. Knowing a constant (comprehension n) and holding a constant are distinct. All constants of Axiom A3 are values set by the Prime Designator, and other designators borrow them from the base space (7-11, 14.6). Thus no matter how deeply one comprehends the constants, K_hold = 0. Values chosen while designing a domain (ε, ρ_vac^Ω, q_Ω, etc.) enter K(𝒫_s). Only the Prime Designator, who sets the constants, has K_hold > 0 (7-11).
- **Activation condition**: whatever lies inside a domain is active only while the designator cognizes it (7-5). Even when accommodation has no upper bound, whatever is uncognized is not activated, so the load stays finite.
- Example [Reality Calculation]: a single address pointing to one out of a googolplex items takes about 3.3 × 10¹⁰⁰ bits, which fits inside the information the cosmic event horizon can hold (roughly of order 10¹²² bits as estimated by Bekenstein-Hawking entropy), whereas listing a googolplex items one by one is incomparably larger. A designator handling vast numbers must compress.

**(7-11) Incompressibility theorem of the Prime Designator** [Reality + VP Definition]

$$
K\big(C_i\!\upharpoonright\!n\big)\ \ge\ n-c_K\quad(\text{A3})\qquad\Longrightarrow\qquad K_{\text{hold}}(\mathfrak{A})=\infty\qquad\Longrightarrow\qquad\Lambda_{\mathfrak{A}}=\infty
$$

- For an algorithmically random real number, the shortest program outputting its first n bits has length at least roughly n bits [Reality: Chaitin's constant has this property]. It cannot be shortened.
- The Prime Designator holds these constants to infinite precision (7-7). Because it carries the entire incompressible infinite sequence of digits, K_hold is infinite, and the cognitive load is infinite as well.
- Relation to the oracle: in (7-7), the constants are computable relative to the Prime Designator. From the side attaching the Prime Designator as an oracle, the computation extracting the constants is free. Yet **being** that oracle means carrying the incompressible infinite digits within oneself. The load arises on the side that carries, not the side that computes. Comprehension received by another designator accessing the oracle (7-6″) is borrowed, so it need not be carried.
- Nor can it be set down. The base space is the domain of the Prime Designator (Theorem 8), and other domains borrow ① and ⑥ from the base space. If the Prime Designator releases cognition, everything resting on it collapses (7-5).
- The same random constants are an unreachable wall for a finite mind (7-6′), and a burden that cannot be set down for the Prime Designator.

**(7-12) Holding: the physics of enforcement** [Reality-Inspired + Derivation + VP Definition, Assumption H22]

$$
P_{\text{remains}}(t)=\frac{1}{\cosh(t/t_g)},\qquad t_g=\sqrt2\,\frac{\ell_s}{c}
$$

$$
t_\Omega^{\text{life}}=\frac{\delta t}{\ln\cosh(\delta t/t_g)}\;\longrightarrow\;\begin{cases}f_s\,t_Z^{\,2}&f_s\gg1/t_g\quad(\text{Zeno regime})\\[2pt]t_g\ \text{(order of magnitude)}&f_s\ll1/t_g\quad(\text{holding does not engage})\end{cases}\qquad\delta t=\frac{1}{f_s},\quad t_Z=\sqrt2\,t_g=\frac{2\ell_s}{c}
$$

- This equation states what enforcement authority X actually does. **Holding means repeatedly returning the tachyon to the hilltop from outside the domain at frequency f_s.** Here f_s is the refresh frequency of (7-10).
- First equation [Derivation]: near the hilltop, the tachyon is an inverted spring (passing from the φ̃_T equation of 1-3 and 1-f to the canonical field φ_T gives m_T² = −1/(2ℓ_s²), Appendix B). The probability that a state placed uniformly at the hilltop remains there after time t is 1/cosh(t/t_g). Here t_g is the growth time over which the instability grows by a factor of e, which in a refined-layer domain (ℓ_s = ℓ_P, 1-i) is √2 t_P ≈ 7.6 × 10⁻⁴⁴ s. The formula was verified numerically. The reset state is, for each mode, the ground state of an upright oscillator with the same curvature magnitude [VP Definition, Assumption H22]. For the homogeneous mode, this is the ground state of an oscillator with ω₀ = γ = |m_T|c²/ħ = 1/t_g; each growing mode uses the ground state at its own growth rate Γ_k, and each non-growing mode uses the ground state at its own frequency as the reference. With this reference, both equations are exact and t_Z equals the Zeno time of reality.
- Read in terms of VP: a tachyon at the hilltop spontaneously proliferates virtual particles. In the homogeneous mode, the mean virtual-particle number after time t is sinh²(t/t_g), and the probability of having none is the equation above. This is the same picture as H10, in which fluctuations are carried by VP. The virtual-particle number is the excitation number of the reference oscillator above. Holding is the act of clearing VP before they proliferate, and the limit in which that excitation number is 0 inside a held bulk is ν_T = 0 in (6-n) (a self-standing sheet has ν_T = 1, 6-n). This ν_T is not the weight of the zero-point contribution in (6-n), but the excitation number above the reset state.
- Second equation: when resetting at every interval δt, this is the time until the probability that the domain remains drops to 1/e.
- **Zeno regime**: when refreshing is much more frequent than the growth time, the lifetime is proportional to the refresh frequency. This has the same form as the quantum Zeno effect in reality (where more frequent measurement of an unstable state slows decay), and the condition for the proportionality to hold (δt ≪ t_Z) is also the same [Reality]. Here t_Z is the Zeno time, equal to 2 t_P ≈ 1.08 × 10⁻⁴³ s in a refined-layer domain.
- **Threshold**: when refreshing is slower than the growth time, holding does not engage. The lifetime drops to the order of t_g independently of the refresh frequency (when refresh does not engage, the time to reach 1/e is arccosh(e)·t_g ≈ 1.66 t_g). The proportionality formula must not be extrapolated into this regime.
- **No anti-Zeno regime** [Derivation]: the lifetime decreases monotonically as the refresh interval lengthens. Slow refreshing merely dulls the holding and never accelerates decay. In reality there exists an anti-Zeno effect in which crude measurement accelerates decay (Kofman and Kurizki, 2001; experiment by Fischer, Gutiérrez-Medina, and Raizen, 2001), but that effect arises when the final states into which decay flows are non-uniform, so it does not apply to this hilltop.

**The cost of a bulk is the spacetime cell count** [Derivation, continuum approximation]

$$
t_\Omega^{\text{life}}\approx f_s\,t_Z^{\,2}\,\frac{V_1}{V}\quad(V\ge V_1,\ \text{Zeno regime}),\qquad V_1=30\sqrt2\,\pi^2\,\ell_s^{\,3}\approx419\,\ell_s^{\,3}
$$

$$
f_s\;\ge\;\frac{c}{a_s}\cdot\frac{N^{(4)}_{\text{site}}}{120\sqrt2\,\pi^2}\approx\frac{c}{a_s}\cdot\frac{N^{(4)}_{\text{site}}}{1675}
$$

- Inside a bulk, the homogeneous mode is not the only growing mode. Every mode with wavelength longer than about 9 cells grows (roughly one per 168 cells). A single refresh resets the entire domain, yet the more modes there are, the greater the probability that at least one has grown in the interim. Counting all modes makes the lifetime inversely proportional to the volume. Here V_1 is that reference volume (counting with the lattice dispersion of (6-j) gives about one growing mode per 161 cells, a shortest growing wavelength of about 8.7 cells along an axis, and V_1 of about 400–417 cells depending on the time discretization, differing by a few percent from the continuum approximation).
- Second equation: to hold a volume V for a duration T, the lifetime must exceed T. Counting V and T in cells yields the spacetime cell count N^(4) of (6-a) directly. **The cost of holding is proportional to the number of spacetime cells held.**
- Combined with (7-10): K is the cost of what is held, and f_s is the cost of how widely and how long it is held. For a fixed cognitive capacity, there is an upper bound on the number of spacetime cells that can be held.

$$
N^{(4)}_{\text{site}}\;\le\;1675\,\frac{a_s}{c}\cdot\frac{\Lambda_s^{\max}}{K(\mathcal{P}_s)+K_{\text{hold}}(s)}
$$

- For a bulk, the activation condition of 14.6 is precisely this equation.
- A world placed inside a domain borrows ① and ⑥ from the base space (7-6′, 14.6), so its tachyon is not something the designator holds. This cost applies only to the bulk of the domain itself.
- A sheet in the equilibrium shape set by its edge and crease lines stands on cognition alone (1-i, Assumption H31) and is therefore independent of f_s. The wall enclosing a bulk is held together with the bulk and is included in the cost above. The cost of holding a bent sheet in its bent shape (14.7) is not determined by this equation. Keeping a charged infinite sheet in place incurs a separate cost to withstand the ρ_vac difference across its two sides (3.2, Assumption H28).

| What is held in a refined-layer domain | Required refresh frequency |
|---|---|
| One reference volume (about 419 cells) for 1 s | 8.6 × 10⁸⁵ Hz |
| The same volume for 1 year | 2.7 × 10⁹³ Hz |
| 1 m³ for 1 s | 4.9 × 10¹⁸⁷ Hz |
| Anything forever | ∞ |

- For a designator with vastly large cognitive capacity, this cost itself is not an issue. It becomes an issue when capacity must be divided among other tasks (14.1).
- **The cost of keeping the base space standing** [VP Interpretation]: because the base space has zero cell spacing (Theorem 8), its growth time also goes to 0. Standing for even a single instant, let alone forever, costs f_s = ∞. This says the same thing as Λ_𝔄 = ∞ in (7-11). The Prime Designator's infinite load is the cost paid for the base space to stand. As the cell size shrinks, the bulk-holding cost counted by (7-12) grows faster than the vacuum zero-point energy contribution of (7-13) below (a⁻⁵ vs. a⁻⁴ in 13.4). Both are infinite at a = 0.
- Point of divergence from reality [Assumption H22]: the Zeno effect in reality is a measurement performed from inside the system. Kofman and Kurizki argued that in radioactive decay the required measurement frequency would destroy the system and is therefore unrealizable. Because VP cognition acts from outside the domain (A4), it does not destroy the domain and is bound neither by the domain's lattice nor by the speed of light. **This is the meaning of X_s = 1.**

**(7-13) Cognition-energy exchange rate** [Reality + VP Interpretation, Assumption H23]

$$
\Lambda_s\le\frac{2E_s}{\pi\hbar}
$$

- Basis [Reality]: a system with mean energy E requires at least a time πħ/(2E) to evolve into a state completely distinguishable from its current state (Margolus and Levitin, 1998). Here E is the energy measured above the ground state. Consequently, the number of operations achievable with energy E cannot exceed 2E/(πħ) per second. Converting 1 kg of mass entirely into energy yields about 5.4 × 10⁵⁰ operations per second (Lloyd, 2000).
- The cognitive load Λ_s is bits × frequency, that is, operations per second. In Appendix B, mass dimension 1 of Λ_s matches the dimension of energy. 1 J corresponds to 6.0 × 10³³ operations per second. Each refresh is counted as one operation (one orthogonal transition of the designator's system). Since rewriting the same value in reality does not require an orthogonal transition, this is a VP Interpretation (Assumption H23).
- **A cognizer inside a domain faces two walls.** The speed wall is Theorem 11, and the energy wall is this equation. Holding one reference volume with 1 bit of description for 1 s costs about 1.4 × 10⁵² J (about 80,000 times the total mass-energy of the Sun), and 1 m³ costs about 8 × 10¹⁵³ J [Reality Calculation, based on the refresh frequency of (7-12)].
- Inside a domain, the more energy one concentrates, the closer one comes to a black hole. A system of radius R cannot perform more than c⁴R/(πħG) operations per second without collapsing, bounded by about 3.7 × 10⁷⁷ operations per second per 1 m of radius [Reality Calculation]. The same reason that prevents storing energy in extended space (14.4) constrains cognition as well.
- **Zero-point energy is the cost of refreshing** [VP Interpretation, Assumption H23]: the zero-point energy of a mode with frequency ω is ½ħω. Substituting this into the exchange rate yields πħ/(2·½ħω) = π/ω, exactly half a period [Derivation]. In reality, being ground-state energy, it cannot be used for computation. Because VP treats virtual particles as real (A1), it counts this as usable energy. This applies the methodology of 0.4 one more time. The reading is as follows: **vacuum virtual particles re-establish each mode once every half-period.** A site where VP have been cleared (6-n) is a site where VP do not re-establish modes. There, it is the designator's refresh (7-12) that re-establishes the tachyon.

**Coincidence of the two infinities** [VP Interpretation]

$$
\underbrace{\sum_{\mathbf k}\tfrac12\hbar\omega_{\mathbf k}\big(\pi/a\big)\to\infty\quad(a\to0)}_{(6\text{-}1)\text{ per-mode zero-point energy magnitudes}}\qquad\Longleftrightarrow\qquad\underbrace{\Lambda_{\mathfrak{A}}=\infty}_{(7\text{-}11):\ \text{load of the Prime Designator}}
$$

- Because the base space has no lattice (a = 0), the sum of per-mode zero-point energy magnitudes is infinite (the net value of (6-1) goes to negative infinity because N_B − N_F < 0; into the exchange rate one inserts the magnitude ½ħω for each mode, counting fermions by magnitude as well, Assumption H23). Substituting this energy into the exchange rate yields precisely the frequency of re-establishing each mode once every half-period (7-13). Reading the Prime Designator's load as the vacuum's work of re-establishing modes, the two are the same quantity [VP Interpretation].
- **"Infinite" (*Muryang*) is both the name of the vacuum and the name of the burden borne by the Prime Designator** (1.1).
- The conclusion that the Prime Designator's load is infinite (Λ_𝔄 = ∞, Theorem 10) is supported along two paths: one is the incompressibility of the constants (7-11), and the other is that the divergence of the vacuum zero-point energy magnitudes gives the same amount of load (6-1, 7-13, Assumption H23).
- In a refined-layer domain, the lattice stops at ℓ_P so the vacuum energy is finite, and the refined-layer designator's load is finite as well (14.6).

### 10.3 Setting and Release of Designation

| Operation | Outcome |
|---|---|
| Setting 𝒫 anew | The domain stands again (any bulk must be held by enforcement authority, 7-5) |
| 𝒫 → 0 | The domain and the contents bound to it vanish. By default, the energy remains as a pressureless gas according to (1-g). This is a transaction transferring domain tension from the ledger to contents (Division ⑦ operation transaction of 3.2, 4-f). The same holds when no one cognizes the domain so that all 𝒫 become 0 (7-5). A sheet vanishes on the growth-time scale (Assumption H31) |

Release erases the **domain**. An **entity** belonging outside the domain is held by the one who designated the parent space (7-5, 3.3), so it remains even when cognition of this domain is released. It has the same status as a ghost that exists even without being observed (6-h).

- Contents that had been incorporated into the domain are contents bound to the domain (3.3). The dust of the vanished domain remains as contents of the parent space.
- When distinguishing whether, after cognition is severed, a sheet unravels through field dynamics alone (a sheet with an edge has the same floor on both sides and therefore unravels on the growth-time scale, about 7.6 × 10⁻⁴⁴ s in the refined layer) versus a sheet that divides space in two (infinite sheets and closed sheets are topologically protected, do not unravel through field dynamics alone, and vanish under the 𝒫 → 0 rule above), "dividing space in two" on the lattice means that cells on opposite sides of the sheet cannot be connected by any path linking only face-adjacent neighboring cells not belonging to the sheet [VP Definition, Assumption H31].

---

## 11. Collected Theorems

Proofs are given at the sketch level; rigorous formalization presupposes the assumptions in Appendix D. Theorem statements carry the status [Derivation], and the assumptions used are listed in the "Uses" and "Basis" lines. Reality bases are tagged sentence by sentence.

**Theorem 1 (Bracket Theorem)**

$$
\text{Exist}(\Omega)\iff0<\mathcal{V}(\phi_T)<\infty\ \wedge\ \exists s:\ \mathcal{P}_s\not\equiv0
$$

- Proof: If 𝒱 > 0, then Θ > 0, so the contents are defined (1-e). If 𝒱 < ∞, then τ_Ω is finite (1-4, 6-e). Both τ_Ω and the vacuum-type constant contribution reside in the ledger and do not enter curvature (3.2); curvature is determined by the contents and the finite ρ_vac^Ω chosen by the designator, and is therefore finite (1-1). If 𝒱 = 0, no fields are defined (Sen's conjecture). Without ⑥, there are no counterterms, leaving the Λ⁴ contribution of (6-1). This contribution is not proportional to g_μν and cannot be transferred to the ledger (6-k); it diverges as Λ → ∞, causing curvature to diverge. For 𝒱 > 0 to be maintained, the bulk must be held (the holding condition of (7-5) is the maintenance of 𝒱 > 0 in the bulk), and the wall enclosing the bulk is held along with it. A sheet stands by cognition alone in the equilibrium shape determined by its boundaries, with cognition fixing the edges and crease lines as boundary conditions (7-5, Assumption H31). Without cognition, there is no domain of integration (7-5). ∎ **① is the lower bound, and ⑥ is the upper bound.**

**Theorem 2 (Switch Consistency)**: For all (σ_on, σ_off, σ_H, σ_g) ∈ {0,1}⁴, the framework is consistent. For intermediate switch values (12.1, Assumption H24), σ_g is treated as a change of coupling value, σ_H as a state maintained by enforcement, and σ_on and σ_off via prescriptions under Assumption H24 (3.1). Zero coupling is a free field; v = 0 is the state in which the Higgs is held at the hilltop (the hilltop is a solution of the equation of motion, the Higgs VP is 0 so there are no fluctuations to roll it off, and enforcement authority maintains that state: 3-a, 6-n, H10, 7-4); σ_on = 0 is the fakeon prescription preserving the Ward identity (2-c, H2); σ_off = 0, σ_on = 1 is the prescription applying the switch to the full 2-point function (2-c′, H26); and σ_on = σ_off = 0 is a theory with no photon lines (below 2-c′). Both prescriptions pay the price of causality (microcausality for σ_off = 0, and unbounded-range causality violation for σ_on = 0 due to a massless fakeon: 2-c, 2-c′). At σ_H = 0, σ_g = 1, the theory in which the quark condensate gives mass to W/Z (3-g) is also consistent in reality. Q_B² = 0 is preserved (6-3). Basis: 3.1, 2-c, 2-c′, 3-g, 6-3. ∎

**Theorem 3 (Creation Conservation)**: For any pair created via ⑤, the sum of electric charge, baryon number, lepton number, and color is 0 (5-a); the rest energy of the pair comes from the VP reservoir, and the kinetic energy comes from the electric field (5-c, 5-d). A created product cannot copy the quantum state of the original. Charge conservation holds for all switch combinations by (2-a), while color neutrality (4-c), baryon and lepton number (5-a), and the CPT mirror (5-b) account for the rest (5-3). An operation that identically copies an unknown quantum state is incompatible with the linearity of quantum mechanics (no-cloning theorem, Wootters and Zurek 1982) [Reality]. "Positive implies negative" is a conservation law, and "a copy cannot become the original" is the no-cloning theorem. ∎

**Theorem 4 (Finiteness)**: Under ⑥, observables are finite, and the continuum limit exists only when approaching a fixed point (6-2, 6-b, 6-c, 6-e, 4-a, 6-k). The U(1) of ② and the Higgs self-coupling of ③ are not asymptotically free. For a pure scalar 4D φ⁴ theory, it has been proved that the interaction vanishes as a → 0 (Aizenman and Duminil-Copin, 2021) [Reality]. VP posits that the combined theory of the Standard Model and gravity possesses an ultraviolet fixed point (Assumption H18). That fixed point supports the continuum limit of ② and ③. ∎

**Theorem 5 (Observation-Cognition Separation)**

$$
\underbrace{\text{Exist}(\lvert\chi\rangle)\not\Rightarrow\text{Obs}(\lvert\chi\rangle)}_{(6):\ \text{about states}}\qquad\underbrace{\text{Exist}(\Omega)\iff\exists s:\ \mathcal{P}_s\not\equiv0\ \text{on }\Omega}_{(7):\ \text{about domains}}
$$

Because the objects of quantification differ, there is no conflict (the second expression writes only the cognition axis; the bulk holding condition and the temporal factor are in (7-5)). ∎ Corollary: Even if excluded from cognition within this domain, entities belonging outside the domain remain via holding by the parent-space designator (7-5, 3.3, 10.3; of the same form as ghosts that exist without being observed, (6-h)).

**Theorem 6 (Boundedness)** = (7-6). The domain of a finite mind possessing only self-comprehension is finite. A mind connected to the Prime Designator has no upper bound on its radius by (7-6″). **Theorem 6′ (Inaccessibility)** = (7-6′). **Theorem 7 (Unboundedness)** = (7-7).

**Theorem 8 (Correspondence Principle)**: If (a) there is no Weyl specification (w_s = 0, 1-a; the Weyl part is determined solely by the matter contribution and the free contribution, so (1-1) coincides with the Einstein equations, and vacuum energy enters as a single integration constant chosen by the designator, 3.2), (b) all switches are 1 and there is no emptying (b_s = 0, 6-n), (c) the tachyon is at the hilltop (φ_T = 0, Θ = 1, 1-e), (d) a → 0 (under Assumption H18), and (e) δ_S = 1 and ε → 1, then VP physics coincides with real-world physics (general relativity + the Standard Model + ordinary thermodynamics). Under (e), the thermodynamic dimension approaches 3, thermodynamic calculations match 3D, actual entropy accumulates proportionally to volume, and the entropy capacity (S-6) remains an unfilled upper bound. **Real-world physics is a special case of VP physics, and the base space satisfies these conditions.** Condition (d) holds exactly in the base space (a = 0, 7-7), whereas ε = 1 in Condition (e) is a limit excluded by A5. In the base space, ε is a random real number so close to that limit as to be observationally indistinguishable from it (A3, S-1).

**Theorem 9 (Unidirectionality of Layers)**: Primitive-layer edits descend to the refined layer, and not conversely. This is because renormalization group flow cannot run backward by the c-theorem and a-theorem (6-m), and refined-layer edits are merely changes within the effective theory that cannot determine the bare theory. Changes along relevant and marginal directions of the bare theory are reflected along the flow (6-p). ∎

- Information-theoretic version [Reality: Lean-Verified, correspondence is VP Interpretation]: (In this item only, g is a measurable map, κ is a Markov kernel, and μ, ν are state distributions.) Translating refinement into a measurable map g or a Markov kernel κ (a transformation assigning a probability distribution over outputs to each input) and distinguishability between two states into KL divergence (Kullback-Leibler divergence, a quantity measuring how much two probability distributions differ), Theorem 9 becomes the data processing inequality.

$$
D_{\text{KL}}(\kappa\circ\mu\,\|\,\kappa\circ\nu)\le D_{\text{KL}}(\mu\,\|\,\nu)
$$

- Even if noise enters refinement (η_s of 7-9), and even if two stages of refinement are composed (multiple stages follow by iteration), distinguishability never exceeds that of the primitive layer. Two states indistinguishable at the primitive layer (D_KL = 0) cannot be distinguished by any refinement. All four results are machine-verified in Appendix G.

**Theorem 10 (Incompressibility of the Prime Designator)** = (7-11).

**Theorem 11 (Impossibility of Enforcement)**

A cognizer embodied inside a domain cannot hold bulk. The lifetime of any bulk it holds cannot exceed about 4.3 times the time cell.

$$
\delta t\ge\frac{\max(a_s,\,L)}{c}\;\Longrightarrow\;t_\Omega^{\text{life}}\le\frac{a_s/c}{\ln\cosh(1/\sqrt2)}\approx4.32\,\frac{a_s}{c}
$$

- Uses: 7-12, 7-2, H16, H22, Axiom A4
- Proof: No process occurring inside a domain can repeat faster than one time cell (a_s/c) (7-2, H16). A body of size L cannot complete a single check faster than the signal crossing time L/c [Reality-Inspired]. Hence δt ≥ max(a_s, L)/c. Since the lifetime in (7-12) decreases as δt increases, the upper bound occurs at δt = a_s/c, giving the expression above. Because only the single homogeneous mode is counted, the lifetime is even shorter for a larger bulk. ∎
- In a refined-layer domain, the upper bound is 4.32 t_P ≈ 2.3 × 10⁻⁴³ s (based on the second formula of (7-12); measured directly by the 1/e definition, about 4.55 t_P). A cognizer of size 1 m has δt ≥ 3.3 × 10⁻⁹ s, about 4 × 10³⁴ times the growth time, so holding fails to engage at all. The bulk collapses on the scale of t_g ≈ 7.6 × 10⁻⁴⁴ s (about 1.66 t_g to 1/e) [Reality Calculation, based on the formula in (7-12) and ℓ_s = ℓ_P].
- Significance: If the Inaccessibility Theorem (Theorem 6′) answers "why one cannot know," this theorem answers "why one cannot enforce." It is independent of intelligence. For a designator who creates only an extended space without knowing ① and ⑥ (14.4), an additional limitation attaches on the enforcement side.

**Theorem 12 (Layer of Dimming)**

Primitive-layer edits act on the parameters of the bare theory (6-o), and any finite dimming applied at the primitive layer manifests at the refined layer only as 0, unchanged, or infinity. Intermediate switch values can be applied only at the refined layer.

$$
r_g=\exp\!\Big[-C(\mu_R)\Big(\frac{1}{\sigma_g^{\,2}}-1\Big)\Big],\qquad C(\mu_R)=\frac{2\pi}{9\,\alpha_s(\mu_R)}\;\xrightarrow{\ \mu_R\to\infty\ }\;\infty
$$

- Uses: 4-a, 4-b, 6-2, 6-o, 6-p, 12-c, H18
- Proof: In ④, multiplying the coupling at the lattice scale μ_R = π/a by σ_g scales the confinement scale by a factor r_g (12-c). By asymptotic freedom (4-a; the logarithmic form is assumed to persist up to the fixed point including gravity, Assumption H18), α_s(μ_R) → 0 as μ_R grows, and C(μ_R) grows without bound. Because the primitive layer has floor 0 (6-o), μ_R → ∞, so r_g → 0 for σ_g < 1 and r_g → ∞ for σ_g > 1. In general, near a fixed point (H18), a perturbation along a relevant direction grows by a positive power of b while flowing down by a scale factor b, and a perturbation along an irrelevant direction shrinks in the same way (6-p) [Reality]. Marginal directions run only logarithmically, so a growing marginal direction (the coupling of ④, C(μ_R) above) goes to 0 or infinity, while a shrinking marginal direction goes to 0 (it is assumed that no exactly non-flowing marginal direction exists at the fixed point of Assumption H18). Since the scale factor from the primitive layer to the refined layer is infinite, only three outcomes reach the refined layer: 0, unchanged, or infinity. ∎
- Significance: **Switch values are discrete at the primitive layer and continuous at the refined layer.** Hard-coding at the primitive layer and fine manipulation at the refined layer (6-p) become a theorem for switches. The only way to apply an intermediate value is to specify the outcome at the refined layer (12-a).

---

## 12. Switch-Combination Tables

Table A and Table B are [Derivation] (3-f, 3-g, 4-e, 2-e); the representative configurations are [VP Definition] (1.2).

**Table A: Combinations of σ_off, σ_H, σ_g (for an intruder made of ordinary matter)**

| # | σ_off | σ_H | σ_g | Atoms | Nucleons | Remaining mass | What happens to the intruder |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | Intact | Intact | 100% | Normal |
| 2 | 1 | 1 | 0 | Dissociated | Dissociated | ~1% | Unravels into a quark-electron gas; 99% of weight drops out of mass |
| 3 | 1 | 0 | 1 | Dissociated | Intact | ~99% | Electrons lose mass and depart at the speed of light; chemical bonds vanish |
| 4 | 1 | 0 | 0 | Dissociated | Dissociated | 0 | All constituent particles scatter at the speed of light |
| 5 | 0 | 1 | 1 | Dissociated | Intact | 100% | Electrons and nuclei ignore each other |
| 6 | 0 | 1 | 0 | Dissociated | Dissociated | ~1% | #2 + no force between charges |
| 7 | 0 | 0 | 1 | Dissociated | Intact | ~99% | #3 + no electric force |
| 8 | 0 | 0 | 0 | Dissociated | Dissociated | 0 | Force-free, massless particles scatter at the speed of light |

In #3 and #7, W acquires a mass of about 28 MeV and Z about 32 MeV (about 28-32 MeV) (3-g).

In #3 and #7, three additional changes occur (Quigg and Shrock, 2009) [Reality].
- The weak force becomes about 8 million times stronger. Low-energy reaction rates increase by a factor of about 6 × 10¹³.
- Pions are eaten by the longitudinal components of W/Z and disappear. The long tail of the force binding atomic nuclei is replaced by W/Z exchange (range about 7 fm, strength about 0.0065 times that in reality), severely weakening nuclear binding. "Intact" under Nucleons in the table means that individual nucleons survive.
- It is undetermined which of the proton and neutron is heavier. If the proton is heavier and the mass difference equals the real-world neutron-proton mass difference, it decays into a neutron in about 15 picoseconds.

**Table B: σ_on**

| σ_on | Result |
|---|---|
| 1 | Light present |
| 0 | Complete darkness. If δ_S = 1, the body cannot shed heat by radiation and warms up (standard human baseline assumption: resting body 100 W, 70 kg, specific heat 3.5 kJ/kg·K; with zero heat loss, about 1.5 °C per hour). If δ_S = 0, the body freezes in its exact form (S-4, Assumption H30). If σ_off = 1, objects in contact or within a few μm exchange heat via the near field (2-e) |

**Representative Configurations**

| Name | Configuration | ID (1.2) |
|---|---|---|
| Base space | #1 + σ_on = 1, δ_S = 1 | 127 |
| Emptied-domain default | #8 + σ_on = 0, δ_S = 0, w_s = 1, b_s = 1 (VP occupancy 0, 6-n; unobserved ghosts remain, Assumption H29) | 0 |
| Dark mode | #1 + σ_on = 0, δ_S = 1 | 63 |
| White space | σ_on = 1 + ⑤ isotropic photon field, w_s = 1 | 64 or higher |
| Extended space | Same configuration as base space, no switches (14.4) | 127 |

Configurations for which w_s (Weyl specification, 1-a) and b_s (emptying, 6-n) are not listed in the table have w_s = 0 and b_s = 0. Together with the thermodynamic dimension δ_S, these are design items separate from the switches.

### 12.1 Dimming and Overdriving [Derivation + VP Definition, Assumption H24]

> **A switch can take any non-negative real value. Between 0 and 1 is dimming; above 1 is overdriving. Intermediate values are used only by refined-layer designators (Theorem 12).**

**(12-a) Where switches act and where they are specified** [VP Definition]

- The couplings in the master equation are values written at the lattice spacing a_Ω (Chapter 3, 6-b). A switch acting on a coupling (σ_g of ④) multiplies that value.
- A refined-layer designator specifies the outcome. The refined layer is the layer that handles the effective theory (6-o), whose variables are the vacuum expectation value v (③), the confinement scale Λ_QCD (④), and the force strength (②). The flow equation (6-2) converts these into the factor multiplying at the lattice scale.
- For ③ and ②, the switches already act on effective variables, so no conversion is needed. σ_H multiplies the vacuum expectation value (held by enforcement authority, 7-4), and σ_off and σ_on multiply the propagator (the full 2-point function including loop corrections, 2-c′) (Chapter 3 table, 2-2, 2-c, 2-c′). ④ acts on the running coupling g_s and therefore requires conversion (12-c).
- **Dimming precision is set by comprehension**: An agent who knows the constant of Division j to relative error δ_j = 2^(−n_j) (under [1, 2) normalization) cannot tune that coupling finer than δ_j (10.1). The "at least 1 bit" of (7-4) is the minimum required to switch on and off; intermediate values require more bits.

**(12-b) Dimming of ③** [Derivation]

$$
\Delta\rho_H(\sigma_H)=\Delta\rho_H\,\big(1-\sigma_H^{\,2}\big)^2
$$

This is the cost of holding the field at h = σ_H v on the Higgs hill of height above the bottom V + Δρ_H = (λ/4)(h² − v²)² (3-a, 3-d).

| σ_H | Cost (relative to full switch-off cost) | Atomic size | Chemical bond energy |
|---|---|---|---|
| 0.99 | 0.04% | 1.01× | 0.99× |
| 0.9 | 3.6% | 1.11× | 0.9× |
| 0.5 | 56% | 2× | Half |
| 0 | 100% | Infinite (dissociated) | 0 |
| 1.1 | 4.4% | 0.91× | 1.1× |
| 2 | 900% | Half | 2× |

- Because the electron mass is proportional to σ_H, the Bohr radius scales as 1/σ_H and the binding energy scales as σ_H (3-e) [Reality: scaling of the Bohr radius and binding energy].
- At σ_H = 0.5, atoms double in size and a body tends to expand to eight times its volume. At σ_H = 2, it tends to shrink to one-eighth.
- **A slope is harder to hold than the hilltop**: At the hilltop (σ_H = 0) and the bottom (σ_H = 1), the slope of the hill is 0. Between them, the slope is nonzero, so one must keep pushing continuously. Dimming is cheap in energy and expensive in cognition.

**(12-c) Dimming of ④: the dimming ratio** [Derivation + Reality Calculation]

$$
r_g\equiv\frac{\Lambda_{\text{QCD}}^{\Omega}}{\Lambda_{\text{QCD}}},\qquad\ln r_g=-\,C_\Omega\Big(\frac{1}{\sigma_g^{\,2}}-1\Big),\qquad C_\Omega=\frac{2\pi}{9\,\alpha_s(\pi/a_s)}
$$

- r_g is the dimming ratio. It specifies the factor by which the confinement scale changes, and 99% of nucleon mass follows this ratio (3-f). It equals 0 when σ_g = 0 and 1 when σ_g = 1.
- Derivation: When g_s enters as σ_g g_s in (4-1) so that α_s at the lattice scale is scaled by σ_g², in the 1-loop running of (4-b) the quantity 1/α_s shifts by (1/σ_g² − 1)/α_s. At 1-loop order, this shift carries unchanged down to lower scales, and the confinement scale is governed by the low-energy value β₀ = 9 (4-b).
- In a refined-layer domain (a_s = ℓ_P), α_s(π/ℓ_P) ≈ 0.0186 and C_Ω ≈ 37.5 [Reality Calculation: 1-loop upward running estimate from α_s(m_Z) = 0.118 with the top-quark threshold included].

| Dimming ratio r_g | Nucleon mass | Lattice-scale multiplier σ_g | Deviation from 1 |
|---|---|---|---|
| 0.1 | About 1/10 | 0.9707 | −2.9% |
| 0.5 | About half | 0.9909 | −0.91% |
| 0.9 | About 0.9× | 0.9986 | −0.14% |
| 1.1 | About 1.1× | 1.0013 | +0.13% |
| 2 | About 2× | 1.0094 | +0.94% |
| 10 | About 10× | 1.0322 | +3.2% |

- **Viewed at the lattice scale, ④ is an extremely sensitive switch.** Raising σ_g by just 1% multiplies the weight of matter by about 2.1, and raising it by 5% multiplies it by about 33. Lowering it by 5% reduces the dimming ratio to about 1/58, but the 1% Higgs contribution that does not follow the dimming ratio (3-f) remains, so the weight drops only to about 1/37.
- Therefore, dimming of ④ is specified via the dimming ratio. Fine manipulation by a refined-layer designator in ④ corresponds to controlling the third and fourth decimal places of the lattice-scale coupling.
- Setting the dimming ratio within 10% requires δ₄ ≤ 0.1/(2C_Ω) ≈ 1.3 × 10⁻³, i.e., at least 10 bits of comprehension of ④ (12-a).
- Use of overdriving: A dimming ratio of 2 doubles an intruder's body weight. It is a means of subduing without switching off.
- Caveat: This is a 1-loop approximation. If overdriving is pushed high enough that the coupling exceeds 1, this formula breaks down. The 1% Higgs contribution to nucleon mass does not follow the dimming ratio.

**(12-d) Dimming of ②** [Reality + VP Definition]

- Because σ_off multiplies the force-mediating piece (2-2), the strength of the force between charges scales by σ_off. The Bohr radius scales as 1/σ_off, and atomic binding energy scales as σ_off².
- σ_on multiplies the propagating-light piece (in the classical equation, it is the choice of Green's function multiplying the field source, 2-c′). The intensity of thermal radiation scales by σ_on (2-e).
- In ②, because the switch acts on the full 2-point function, it scales by the same ratio at the lattice scale and the effective scale (no conversion is needed, 12-a).

### 12.2 Gradient Force [Reality + Derivation]

**(12-e) A gradient in dimming produces a force**

$$
\mathbf a=-c^2\,\nabla\ln m\;\approx\;-0.99\,c^2\,\nabla\ln r_g\quad(\text{ordinary matter, when tilting ④})
$$

- Basis [Reality]: When coupling constants vary with position, particle masses become functions of position, and bodies experience a force toward decreasing mass. This force has been studied in string-theory dilaton models (Damour and Polyakov, 1994). It varies slightly with a body's composition, violating the equivalence principle.
- **Momentum and energy** [VP Definition, Reality-Inspired]: A specified gradient (dimming ratio, Higgs) breaks spatial translation symmetry, so momentum is not conserved. If the gradient does not vary with time, energy is conserved (Noether's theorem, of the same form as fixed boundaries in Assumption H31; a real-world dilaton is a dynamical field and recoils with the momentum, Assumption H24).
- **A relative dimming-ratio gradient of 1.1 × 10⁻¹⁶ per m produces 1 g (gravitational acceleration of about 9.8 m/s²).** In terms of the lattice-scale σ_g, this is 1.5 × 10⁻¹⁸ per m [Reality Calculation].
- Because 99% of weight comes from ④ (3-f), almost all matter experiences the same acceleration. The 1% difference is the Higgs contribution.
- **"Down" in white space** [VP Interpretation]: When the Weyl tensor is specified and there is no matter inside or outside the domain, there is practically no directional gravity ("down") (1-a). The filling light is also contents and creates curvature (the ledger table of 3.2; because its pressure is 1/3 of its energy density, it is not a vacuum-type contribution under Rule 1), yet even at the edge of a 1 km-radius domain filled with a flux of 1000 W/m² crossing one side, the inward acceleration is only about 8.3 × 10⁻²⁹ m/s², far too weak to stand on [Reality Calculation: active mass density basis]. To let visitors stand on their feet, a refined-layer designator tilts the dimming ratio in one direction. This is how ground and sky are established in white space (14.3).
- **Boundary acceleration** [VP Definition]: If the gradient is a step, the energy corresponding to the reduced mass follows the three dispositions of (4-f). If release is chosen, energy conservation (1-c) pays it back as velocity: a nucleon entering a domain with ④ switched off converts 99% of its mass into kinetic energy. If reclamation is chosen, the velocity remains unchanged.
- **A Higgs gradient pushes like an electric field** [Derivation]: A gradient in σ_H accelerates electrons about 100 times more strongly than nuclei, because all of the electron's mass comes from ③ whereas only 1% of a nucleon's mass comes from ③ (3-f). A gradient of 10⁻⁶ per m pushes electrons away from nuclei with a force equivalent to an electric field of about 0.5 V/m. Inside a conductor, an opposing electrostatic field (about 0.5 V per m) builds up to balance this force. If the gradient is held fixed, this force is conservative, so its line integral around a closed circuit vanishes and it cannot drive a continuous current (it is not a battery).

---

## 13. Fractal Space and Self-Products

### 13.1 The Menger Sponge Is the Form of ⑥ [Reality, VP Interpretation]

$$
D_0=\frac{\ln20}{\ln3}=2.7268330\ldots
$$

It is the figure obtained by repeatedly dividing a cube into 27 cells and keeping 20 of them. Viewing a cubic lattice again at scale factor 3 resembles block-spin renormalization (an actual technique of ⑥ that groups multiple cells into one to change scale). However, block-spin averages all 27 cells into one cell, whereas the Menger sponge discards 7 cells and keeps 20. In that it removes a subset of sites, it is closer to decimation (renormalization that integrates out a subset of sites). When the fixed-point self-similarity of ⑥ (6-d) solidifies into geometry, it becomes a fractal born from the cubic lattice.

| One step of the Menger sponge | VP physics |
|---|---|
| 7 removed cells = 1 center + 6 face centers | ⑦ + ①-⑥ |
| 20 remaining cells | 20 independent components of the Superior Tensor |

This fractal is the **canonical form of a primitive-layer domain** (6-o). A refined-layer domain is what results from stripping away roughness to make it smooth (non-fractal), and this stripping away resembles decimation in renormalization and is therefore irreversible (Theorem 9). Because a single short rule ("keep 20 out of 27 cells") refines without end, it also serves as a generator that packs nearly infinite sites into a finite rule (14.6).

| Dimension D | Cell-count factor per 1 bit of comprehension (7-3, for sufficiently large comprehension) |
|---|---|
| 3 (base space) | 8 |
| 2.7268 (Menger sponge) | About 6.62 |
| 7.4356 (1st self-product) | About 173 |
| 55.288 (2nd self-product) | About 4.4 × 10¹⁶ |

- Machine verification [Reality: Lean-Verified]: For the Menger sponge constructed directly from the definition at the start of this section (starting from a cube and taking the infinite intersection of repeatedly keeping 20 cells), **Hausdorff dimension = exactly ln 20 / ln 3**, **3D volume = 0**, and **2D area = ∞** have been machine-verified (Appendix G, Rounds 5 and 6). The equality is a result established by Moran (1946) and Hutchinson (1981), and the lower bound was proved via an independent route using the ternary grid structure of the Menger sponge.

### 13.2 Real-Fold Self-Products [Reality-Inspired, VP Definition]

$$
Y_{k+1}=Y_k^{\times D_k}\;\Longrightarrow\;D_{k+1}=D_k^2\;\Longrightarrow\;D_k=D_0^{\,2^k}
$$

Because the dimension of a product space formed by pairing self-similar sets adds, taking an n-fold product yields n·D [Reality]. In general, this is an inequality stating that the product dimension is at least the sum, with equality for sets whose box-counting dimension equals their Hausdorff dimension. Continuously extending this to a real number D of factors is a VP operation (the same idea as dimensional regularization, Assumption H7).

| k | D_k (using D₀ = 2.726833) |
|---|---|
| 0 | 2.726833 |
| 1 | 7.4356182 |
| 2 | 55.288418 |
| 3 | 3,056.8092 |
| 4 | 9,344,082.4 |
| 5 | 8.7311876 × 10¹³ |
| 6 | 7.6233636 × 10²⁷ |
| 7 | 5.8115673 × 10⁵⁵ |

Using the exact value ln 20 / ln 3 gives 7.6233686 × 10²⁷ at k = 6.

### 13.3 Measure [Reality]

$$
\mathcal{H}^s(Y)=\begin{cases}\infty&s<D\\0&s>D\end{cases}
$$

- k = 0 (D < 3): 3D volume 0 (Lean-verified, Appendix G, Round 5), area ∞ (Lean-verified, Round 6). The verified statements are mathematical facts about the Menger sponge. Taking the Menger sponge as the form of a primitive-layer domain is a VP Interpretation (13.1).
- **A space made solely of walls** [Reality: Lean-Verified + VP Interpretation]: The Menger sponge has volume 0 and infinite area. It is a space with no bulk, only walls. There is no bulk to hold (7-5); every planar facet of the outer surface is bounded by crease lines fixed by cognition and stands flat by tension alone, and the limit figure stands because every finite stage stands (Assumption H31). Thus even a designator without enforcement authority (X = 0) can maintain this domain.
- **The area is infinite, yet the wall energy is 0** [Derivation]: The wall thickness is one cell, and the tension is proportional to the cell size (1-i). Each outer face of the sponge carries a full kink (tension 𝒯_Ω = π√2 τ_Ω a_s), and the solid interior sits at the other minimum and is therefore not bulk [VP Definition]. Outer surfaces lying on cell faces are shifted to the neighboring cell only for the space-partitioning test, while area and energy are counted on the faces where the kinks lie. Constructing a sponge of side length L up to stage k gives cell size L/3^k and surface area L²[2(20/9)^k + 4(8/9)^k] [Reality Calculation: verified by cell counting for k = 0-3].

$$
E_k^{\text{wall}}=\pi\sqrt2\,\tau_\Omega\,L^3\Big[2\Big(\tfrac{20}{27}\Big)^{k}+4\Big(\tfrac{8}{27}\Big)^{k}\Big]\;\xrightarrow{\ k\to\infty\ }\;0
$$

- The thinning of the walls (3^−k) outpaces the growth of the area ((20/9)^k). As k grows, the bracketed factor approaches twice the sponge volume (20/27)^k. **Having zero volume and having zero wall energy are the same statement.**
- In any finite-stage sponge, every planar facet of the outer surface is bounded solely by crease lines, and because cognition fixes the crease lines as boundary conditions, the flat shape of each facet is the unique equilibrium standing by tension alone (Assumption H31). That the tension goes to 0 (1-i) means that the wall energy goes to 0. Because mass per unit area also goes to 0 together with the tension ("as cells shrink, walls become lighter" in 1-i), small tension alone is not the reason it stands. The reason it stands despite being a closed shape made solely of walls is that every finite stage stands, so the limit also stands (Assumption H31).
- Caveat: If stopped at a finite stage, it is not 0. At stage 73, where 1 m is subdivided down to Planck cells, the bracketed factor is about 6 × 10⁻¹⁰. Setting τ_Ω to the refined-layer value gives a wall energy of about 1.5 × 10³⁶ J (equivalent mass about 1.7 × 10¹⁹ kg) for a 1 m sponge, so a sponge stopped at a finite stage is not free. The conclusion relies on the sponge being an infinitely iterated limit figure (13.1) and the primitive-layer floor being 0 (6-o).
- k ≥ 1 (D > 3): 3D volume is ∞, and it cannot be embedded in 3D space. VP Interpretation: Therefore it exists only as a separate pocket space disconnected from the base space (Assumptions H7, H25).
- Because its dimension is non-integer, it does not mesh with any integer-dimensional means.

**Invariant ratio: No matter how many times it is self-multiplied, there is no bulk** [Derivation, Assumption H25]

Let A_k be the dimension of the ambient space in which the self-product space Y_k is embedded. Initially A₀ = 3. Taking the D_k-fold self-product of the previous space also multiplies the dimension of the ambient space by D_k.

$$
A_{k+1}=A_k\,D_k,\quad D_{k+1}=D_k^{\,2}\;\Longrightarrow\;\frac{D_k}{A_k}=\frac{D_0}{3}=\frac{\ln20}{\ln27}\approx0.9089\quad(\text{all }k)
$$

| k | Dimension D_k | Ambient-space dimension A_k | Ratio |
|---|---|---|---|
| 0 | 2.7268 | 3 | 0.9089 |
| 1 | 7.4356 | 8.1805 | 0.9089 |
| 2 | 55.288 | 60.827 | 0.9089 |
| 6 | 7.62 × 10²⁷ | 8.39 × 10²⁷ | 0.9089 |

- No matter how many times it is self-multiplied, the self-product space has dimension about 90.9% of its ambient space. A set of dimension strictly smaller than its ambient space has zero volume as measured by that ambient space's ruler [Reality].
- **There is no bulk at any stage.** This does not conflict with the measure mismatch above: the former is measured with a 3D ruler, whereas the latter is measured with the ruler of its ambient space.
- The ratio ln 20 / ln 27 is simply the definition of the Menger sponge (20 out of 27 cells) carried directly into logarithms.

### 13.4 Four Types of Space [VP Interpretation]

| | Interior (bulk) | Lifetime | Cost paid |
|---|---|---|---|
| Base space of the Prime Designator | Present | Eternal | Infinite cognitive load (7-11, 7-12) |
| Refined-layer bulk domain | Present | While held | Finite cognitive load (7-10, 7-12) |
| Refined-layer sheet domain (only an equilibrium-shape sheet with no bulk, 14.2) | Absent | Eternal | Maintained by cognition alone (X = 0 possible, 7-5, Assumption H31). Almost no cognitive load (7-10). Wall energy scales with area (14-a) |
| Primitive-layer Menger sponge domain and self-product spaces | Absent (volume 0 measured by the ambient space's ruler, 13.3) | Eternal | None. No bulk to hold, and wall energy is also 0 (13.3, Assumption H31) |

"Eternal" in Lifetime means there is no time limit; any domain stands only as long as there is someone cognizing it (7-5).

> **A space with an interior must be held, and a space that is eternal without holding has no interior. To have both, one must bear infinity.**

- When a primitive-layer designator obtains enforcement authority (X = 1), it can hold bulk for the first time.

**Layer floor and the cost of bulk** [Derivation]

The growth time and reference volume depend on the cell size (t_g = √2 a_s/c, V_1 ≈ 419 a_s³, 7-12). The refresh rate required to hold the same volume for the same duration is inversely proportional to the fifth power of the cell size.

| Cell size | Cost of holding bulk | Example |
|---|---|---|
| Stops at ℓ_P (refined layer) | Finite | Refined-layer domain |
| 0 (base space) | Infinite | Paid by the Prime Designator |
| 0 (primitive-layer limit figure) | Infinite if bulk is placed, 0 if none is placed | Menger sponge domain places none |

- The only way a space whose cell size is shrunk to 0 can stand without paying a cost is to discard bulk. The Menger sponge is that form.
- "Stopping resolution at the Planck scale" in 14.6 gains one more meaning: it keeps vacuum energy finite (7-13) and allows bulk to be held at finite cost.
- Bulk held by a primitive-layer designator is cheaper the larger the cell size. This points in the same direction as why primitive edits are large and coarse (6-p).

**Vacuum of fractal space** [Derivation]

- d³k in (6-1) becomes d^Dk in a D-dimensional space. The number of modes diverges as Λ^D, and the vacuum energy as Λ^(D+1). In the space after 6 self-products, the exponent is about 7.6 × 10²⁷. VP Interpretation: The budget for primitive editing is the number of modes (degrees of freedom) of this space. Counted over all momentum cells of a cubic lattice, it equals the number of cells, i.e., the number of sites (6-a), and grows as Λ^D in D-dimensional space. These are the sites used by the generator that packs nearly infinite sites into a finite rule (13.1, 14.6). The vacuum energy (Λ^(D+1)) is not the budget.
- Caveat: On a fractal, the dimension governing mode counting is strictly the spectral dimension, which can differ from the Hausdorff dimension [Reality]. When quoting numbers in this document, we write only "of order D."

---

## 14. Applications

### 14.1 Domain Collisions

This follows (7-9).

- **Same layer**: The side holding enforcement authority wins; if both hold it, the result is a stalemate; if neither holds it, there is no authority and the settings of both domains remain overlapping (7-9, Step 1).
- **Different layers**: Edits in the primitive layer descend into the refined layer. A refined-layer designator can cancel them only by holding countering authority on each channel, and can hold out only with spare cognitive capacity to sustain the cancellation.
- **How a refined-layer designator wins**: Acquire countering authority on every channel, enter a stalemate with spare cognitive capacity remaining, and maintain the cancellation. The stalemate is then locked in the refined layer, where the side capable of fine-grained manipulation holds the advantage.
- **How a primitive-layer designator wins**: Push edits through a channel where the opponent lacks countering authority, or drive the opponent's cognitive load above capacity.
- Microscopic mechanism (7-12): Cancellation and holding share the same cognitive capacity (7-9, Step 3). The more capacity is spent on cancellation, the slower the refresh rate for holding the bulk becomes; the moment the lifetime falls shorter than the stalemate duration, the refined-layer domain closes.
- A sheet has an orientation and can be blocked only by an oppositely oriented sheet (14.7; the front and back of a sheet with an edge are set by the designator when raising it, Assumption H33).

### 14.2 Sheet Domains: Spatial Cutting [VP Definition]

[VP Definition] A sheet domain is **a refined-layer domain unfolded into a sheet**. The sheet is a kink formed by the domain's tachyon (1-i). When a sheet passes through the interior of an object, a single layer of atomic cells along the sheet's path is incorporated whole (3.3) and experiences the sheet's settings; while within the decision width, the contents of the incorporated cells receive the value on the sheet's midplane (Θ_Ω = 1) as support (3.3, Assumption H20). Because a self-standing sheet does not hold the tachyon at the hilltop via enforcement authority, ν_T = 1 on the central cell; therefore, even if emptying is applied, it cannot satisfy the "zero VP" condition of (6-n).

**(14-a) Cost scales with area** [Reality + VP Definition]

$$
E_{\text{cut}}=\mathcal{T}_\Omega\,A,\qquad\mathcal{T}_\Omega=\pi\sqrt2\,\tau_\Omega\,\ell_P\approx4.0\times10^{10}\ \text{J/m}^2
$$

| Area | Cost | Comparison |
|---|---|---|
| **1 m²** | **approx. 4.0 × 10¹⁰ J** | **approx. 10 tons of TNT** |
| One soccer field (approx. 7,140 m²) | approx. 2.9 × 10¹⁴ J | approx. 4.6 Hiroshima bombs |
| 1 km² | approx. 4.0 × 10¹⁶ J | approx. 9.6 megatons of TNT |
| Earth's cross section (approx. 1.28 × 10¹⁴ m²) | approx. 5.1 × 10²⁴ J | approx. 13 times the Chicxulub impact (estimated at approx. 4 × 10²³ J) [Reality Estimate] |

- **Thickness does not enter the cost.** The kink solution has zero thickness, and the lattice regulates it to a single cell (ℓ_P).
- **No holding is required.** A flat wall stands on its own (1-i). Even a sheet with an edge does not unravel on its own because it is defined by cognition, and because cognition fixes its edge, when the edge lies in a single plane the flat shape is an equilibrium sustained by tension alone (Assumption H31). A bulk domain requires enforcement authority to hold its entire volume (7-5), whereas a sheet requires only cognition.
- **Cognitive load is also negligible** (7-10). A plane is described in two lines: "position, orientation." Even for a finite sheet, adding the shape of the edge fixed by cognition still takes only a few lines if the shape is simple (Assumption H31).
- This is why it is a shortcut. Energy scales only with area, and cognition costs only two lines.

Comparison: opening a slab of thickness d as a domain instead of a sheet, and switching off ③ inside it, costs Δρ_H·A·d (3-d).

| Thickness of a 1 m² slab | Cost to switch off ③ | Comparison |
|---|---|---|
| 1 mm | approx. 2.5 × 10⁴² J | approx. 4.6 times the total mass-energy of Earth |
| One layer of atomic cells (steel, approx. 0.23 nm, 3.3) | approx. 5.6 × 10³⁵ J | Light emitted by the Sun over approx. 47 years |
| Atomic nucleus size (10⁻¹⁵ m) | approx. 2.5 × 10³⁰ J | Light emitted by the Sun over approx. 1.8 hours |

**(14-b) Hardness does not enter the calculation** [Reality + VP Definition]

The energy required merely to split an object in two is small. Breaking 1 m² of steel along a single atomic layer takes only a few J (surface energy). A blade fails not for lack of energy, but because it cannot selectively sever that single layer alone. Because sheet-cutting incorporates that entire layer and **alters the conditions of existence themselves**, the strength of any material along that plane drops to zero.

**(14-c) Three types according to sheet settings**

| Type | Sheet settings | What happens to the incorporated single layer of atoms | Result |
|---|---|---|---|
| Electromagnetic cut | σ_off = 0 | The incorporated single layer of atoms unbinds, and interatomic bonds also lose the electromagnetic force (2-c′, Assumption H26, Ch. 12 Table A, #5) | Clean separation. The released energy is only that of chemical bonds and electron binding in a single atomic layer (approx. 10⁵ J per m² of steel), negligible compared to sheet tension or a gluon cut |
| Gluon cut | σ_g = 0 | Atomic nuclei unbind | If 99% of the mass in a 1 m² steel cross section (one layer of atomic cells, 3.3) is released, that yields approx. 1.6 × 10¹¹ J, equivalent to approx. 38 tons of TNT. Choosing release makes it **explode as it cuts** |
| Existence cut | Incorporate, then collapse the sheet (Θ → 0) | Vanishes along with the sheet (10.3) | Anything is severed together with its space |

- **Gravity crosses the sheet.** Because the force component of gravity cannot be switched off (1-a), the two severed pieces continue to feel each other's weight.
- **The trap of electromagnetic cuts** [Reality + VP Interpretation]: If the sheet is withdrawn immediately, the cut faces can re-bond. Clean metal surfaces brought into contact in vacuum spontaneously weld together in reality (cold welding). To guarantee a cut, one must pull the two pieces apart, leave the sheet standing in place, or use an existence cut. Because an equilibrium-shape sheet requires no holding (14-a, Assumption H31), leaving it standing costs only cognition.
- **Fate of the released energy** [VP Definition, Reality Calculation: based on 𝒯_Ω of a refined-layer domain]: Selected by the refined-layer designator according to (4-f). Choosing reclamation produces a silent cut, choosing release causes an explosion simultaneous with the cut, and choosing tachyon materialization leaves pressureless dust along the cross section. In an existence cut, if nothing is chosen, the energy automatically turns into tachyon matter by (1-g). For steel, combining the vanished layer of atomic cells and the sheet tension yields approx. 2.2 mg of dust per m².
- **When withdrawing the sheet**: The same three dispositions apply to the sheet tension (4.0 × 10¹⁰ J per m²). If release is chosen, the entire swept cross section detonates at approx. 10 tons of TNT per m².

**Cutting by a designator who cannot alter the laws** [VP Definition, Assumption H34]: A designator who does not know ① and ⑥ and creates only extended space (14.4) cannot use the three types that alter sheet settings. Instead, the designator drapes the boundary of the extended space (not a sheet of domain tachyons, but the rim of the overlap) across the target, incorporates the interior of the boundary (3.3), and then uncouples the overlap to detach that piece of space. The incorporated portion moves with the extended space and breaks away intact. Because the laws remain unchanged, the detached portion itself is undamaged. Since this cut is not a sheet, it cannot be blocked by an oppositely oriented sheet; if the target lies inside another designator's domain, it is blocked only by the same-layer enforcement-authority check (7-9, Step 1).

### 14.3 Appearance: Black Disk and White Space [VP Interpretation]

- **σ_on = 0**: The domain returns no light whatsoever. A sphere of zero reflectance has no shading, reflection, or rim lighting, so it does not look three-dimensional; from any angle, it appears as **a black disk cut out of the scenery**. Because it blocks light, it casts a shadow. In the emptied-domain default, the vacuum energy that generates curvature is zero (selectable whenever ρ₀ ≤ 0, 3.2), so there is no gravitational lensing either.
- Why the domain is black: Light cannot enter a domain with σ_on = 0. By default, the energy of light striking the wall is reclaimed into the VP reservoir (3.3). It does not bounce off like a mirror.
- The wall's mass is approx. 0.22 mg per m² (a bulk wall is a half-kink, 1-i). It is nowhere near enough to bend the background scenery.
- **White space**: Setting σ_on = 1 and filling the interior with an isotropic photon field via pair annihilation of pairs produced by ⑤ creates a white space without end or boundary. Because luminance is uniform everywhere, distance, direction, and depth cannot be discerned (the same principle as the Ganzfeld effect and whiteout in reality). From outside, it appears as a shadeless white disk. Filling it with light costs energy via ⑤.

How to create "down" [VP Interpretation]: When Weyl specification is applied and no matter is present inside or outside the domain, there is effectively no directional gravity ("down") inside the white space (1-a). Although the filling light is also contents and produces curvature (3.2), even at the edge of a 1 km-radius domain filled with a one-sided flux of 1000 W/m², the acceleration is approx. 8.3 × 10⁻²⁹ m/s², far too weak to stand on [Reality Calculation: active mass density basis]. To give a visitor a surface to stand on, tilt the confinement scale very slightly in one direction (12.2).

**What is felt nearby** [Reality Calculation + VP Interpretation]

This is what a person standing beside the black disk feels.

| Sensation | Cause | Magnitude |
|---|---|---|
| **Chill** | The disk swallows light and returns none. Thermal radiation is also light | Absorbs 459 W per m² from a 300 K environment; approx. 5.8 kW for a 1 m radius. In a 293 K (20 °C) room, 306 K skin facing a disk filling the forward hemisphere loses heat by radiation approx. 6 times faster than when facing an indoor wall in the same direction |
| **Wind** | Air incorporated into a default domain disperses and does not return | In the atmosphere, approx. 140–240 kg of air per m² per second is sucked in. A wind close to the speed of sound blows toward the disk |
| **Anechoic silence** | Air carrying sound does not return | No echo comes back from the direction of the disk |

- How to eliminate the wind: If the domain is set to dark mode (only σ_on = 0, with all other settings identical to the base space, Ch. 12) instead of the default, incorporated air does not disperse. Pressure equalizes rapidly and the wind ceases. The black appearance is maintained by σ_on = 0 alone. Leaving a default domain inside and wrapping only an outer shell in dark mode does not stop the wind, because air passes through the shell and disperses at the inner wall (3.3).
- **Advanced echo** [Reality + VP Interpretation, Assumption H2]: Electromagnetism in dark mode (σ_on = 0, σ_off = 1) is the average of retarded and advanced propagation (2-d; a consequence of VP accepting the macroscopic causality violation of a massless fakeon, 2-c). Half of the force felt by a charge comes from the other charge's motion a time r/c **in the future**. At 1 m this is 3 nanoseconds and imperceptible, but in a domain 1 light-second (approx. 300,000 km) across, it precedes the source by 1 second. In dark mode, half of a signal arrives before it is sent.

### 14.4 Extended Space [VP Definition]

Even a designator who does not know ① and ⑥ can create a vacuum space by fixing a single location in the base space (a dimensional overlap point, the reference point at which extended space is opened in overlap) as an axis and stretching the spatial metric. This is **extended space**.

- ① and ⑥ are borrowed from the base space. Thus it can be created even when N_Ω = 0 in (7-3), but it is not a domain. The boundary of an extended space is not a sheet of domain tachyons but the rim of the overlap; unlike ordinary passage through identical settings (3.3), the designator can incorporate the interior across which the boundary is draped and detach it together when uncoupling the overlap (14.2, Assumption H34).
- The base space's VP remain intact, and the intermediate dimension d_S comes along with them, so it is **subject to entropy and quantum mechanics.**
- It has no switches. It appears as a transparent vacuum bubble through which light passes.
- To use VP energy inside extended space, one must draw it on demand rather than store it. Energy in the VP reservoir stays on the ledger and produces no curvature (3.2), whereas the moment it is withdrawn and stored, it becomes contents, generates curvature, and collapses into a black hole if too much is accumulated (see the calculation in 3-h).
- Even if a designator who created extended space measures the tension of another designator's sheet, n₁ does not increase. That value is a design value chosen by the designator who raised the sheet (7-6′).
- The same barrier, that concentrating energy triggers collapse, also applies to cognition (7-13). A designator whose body resides inside a domain cannot hold a bulk either by speed (Theorem 11) or by energy.

### 14.5 Cross-Section Texture [VP Interpretation]

- Cutting the base space or extended space leaves virtual particles of the active ②, ③, and ④ clinging to the cross section, making it feel **rough.**
- A domain with all switches turned off and emptying applied (an emptied domain) has no VP by (6-n), so it feels **smooth.** The lattice remains, but its spacing is far below the threshold of sensation.

> Smoothness comes not from the absence of a lattice, but from the absence of VP. The base space has no lattice (a = 0) yet is rough; an emptied domain has a lattice yet is smooth.

Any being capable of manipulating space cannot fail to sense whether VP are present. If it feels smooth, VP are genuinely absent.

### 14.6 Placement and Activation of Multiple Worlds [VP Definition, VP Interpretation]

This covers the case of a refined-layer designator connected to the Prime Designator (7-6″) arraying multiple worlds inside a domain. One world is counted as a unit encompassing its entire timeline from the beginning together with all parallel universes within it.

$$
\#\{\text{placeable worlds}\}\ \text{no upper bound}\quad(\exists\,\mathfrak{A}),\qquad\#\{\text{active worlds}\}=\#\{u:\ \mathcal{P}_s(u)=1\}
$$

- As long as the Prime Designator exists, there is no upper bound on the number of placeable worlds. (Here u denotes a single world, and 𝒫_s(u) = 1 is shorthand for 𝒫_s(x, k, t) of Section 10.1, meaning 𝒫_s ≢ 0 on u.)
- Worlds are active only to the extent that the designator cognizes them. Numbers too vast for the cognitive architecture, or details demanding unnecessary computation, remain inactive unless cognized. Hence capacity is infinite while load remains finite (7-10).
- The content of the cognitive load is given by (7-12). The refresh frequency for holding a bulk is proportional to the number of spacetime cells being held. A sheet in the equilibrium shape determined by its edges and crease lines stands by cognition alone (1-i, Assumption H31) and incurs none of this cost. The wall enclosing a bulk is held together with the bulk.

**Management methods**

| Method | Description |
|---|---|
| Hold a single field | Excitations of the same field, or objects drawn from the same template, are bundled together at near-zero cost |
| Hold the rules | Management cost is set not by the size of a world, but by the length of the rules generating it |
| Stop resolution at the Planck scale | Infinite resolution has infinite cost. The price is Lorentz symmetry breaking below the cell size (6-j) |
| Do not watch everything | Each world's ① and ⑥ are borrowed from the base space and run on their own. The designator periodically analyzes the world and injects variables |

- **Energy**: Managing a world does not switch off its switches. Because each world's energy is conserved on its own ledger, the additional energy required for management is virtually zero, and the cost is purely cognitive.
- **Creation and placement**: Writing new conditions for a world is primitive-layer hardcoding (6-p). A fractal domain is its generator (13.1). A refined-layer designator places, aligns, activates, restores worlds, and modifies settings within the fixed conditions.

### 14.7 Properties of Sheets [Reality + VP Definition]

**(14-d) Sheet orientation and pair annihilation**

Basis [Reality]: In Sen's descent relations, a kink on an unstable brane is a brane of one lower dimension, and an anti-kink is its anti-brane (Sen, 1999). When a brane and an anti-brane meet, a tachyon appears between them and they vanish together (pair annihilation). Fluctuations on a kink obey the Dirac-Born-Infeld action exactly (Sen, 2003). A slight perturbation of a kink propagates as a wave along that brane.

| Relation between two sheets | Outcome |
|---|---|
| Parallel, same orientation | Cannot arise within a single field. Because there are only two minima, two neighboring sheets dividing space in the same field always have opposite orientations (1-f, 1-i). Sheets from different domains belong to different fields (3.3) and exchange no tachyon force regardless of orientation, so they can be stacked. Gravity from the sheets' mass remains, but at approx. 0.45 mg per m² it is negligibly small. A charged sheet experiences a pressure equal to the vacuum-energy difference across it (3.2) [VP Definition, Reality-Inspired: there is no force between identical BPS branes. In reality, the no-force condition is a cancellation between graviton-dilaton attraction and Ramond-Ramond repulsion, whereas VP sheets merely belong to different fields and lack tachyon force while gravity is not cancelled] |
| Parallel, opposite orientation | Attract each other and pair-annihilate, releasing 2𝒯_Ω ≈ 8.0 × 10¹⁰ J per m² |
| Intersecting obliquely | Pair annihilation spreads along the line of intersection |

- **Only an oppositely oriented sheet cut can block a sheet cut.** Hardness cannot stop it (14-b); only someone able to raise an oppositely oriented sheet in the same field can block it. The front and back of a sheet with an edge are chosen by the designator when raising it; when two sheets with opposite front/back orientations overlap, they pair-annihilate over the overlapping area and the resulting energy is handled by (4-f) (Assumption H33).
- **It must be the same field.** A sheet is a kink in the tachyon field of the domain that raised it. Raising an anti-kink in that field requires enforcement authority over that field. The same-layer enforcement-authority check (7-9, Step 1) directly determines the qualification to cancel a sheet. In a stalemate (both designators have X = 1), neither side holds domination over the overlapping region and therefore cannot raise an anti-kink in the opponent's field (7-9, Step 1; sheets between two designators of equal enforcement authority cannot be blocked, leaving only evasion or a counter-slash).
- **Orientation is a discrete quantity.** Front versus back cannot be changed continuously, so it is flipped by primitive-layer hardcoding (Assumption H32). A primitive-layer designator cannot finely bend a refined-layer sheet (6-p), yet can invert it whole.
- **The annihilation energy** is likewise subject to the three dispositions of (4-f). The choice belongs to the side that raised the anti-kink, namely the enforcer holding domination over the overlapping region.

**Residual sheets** [VP Interpretation]

- A sheet in the equilibrium shape determined by its edges and crease lines requires no holding. It stands as long as someone cognizes it, and remains in place unless withdrawn by the designator who raised it. If no one cognizes it, the sheet vanishes along with the domain (7-5, 10.3), and its energy turns into tachyon matter on the growth-time scale (1-g, Assumption H31).
- On an old battlefield, if the designator who raised it or someone else still cognizes it, an invisible surface may remain. It is a surface that severs the bonds of whatever passes through: a **scar in space**.

**Ripples on a sheet** [Reality-Inspired]

- Perturbing a sheet sends ripples running along it at the speed of light. A sheet can bend and vibrate.
- A sheet bent away from the equilibrium shape determined by its edges and crease lines becomes a curved wall that tension tries to restore to that shape (1-i, Assumption H31), so it must be held while used in a bent state. **A straight slash is free; a curved slash costs cognition.**

---

## 15. Decision Log

| Item | Resolution | Basis |
|---|---|---|
| Referent of "Infinite" (*Muryang*) | Number of cells. Infinite energy is a consequence | 6-a |
| "Cubic" (*Ipbang*) | Equal-time slice of a local cubic spacetime lattice (cubic cells) | A2 |
| Contradiction between ⑥ and ⑦ | Separation of observation (state) / cognition (domain) | A4, Theorem 5 |
| Tachyon | Instability, not superluminality | 4.1 |
| Sign of zero-point energy | Bosons +, fermions − | 6-1 |
| Lorentz violation | Broken below the lattice scale and restored in the continuum limit; counterterms remove the violating piece | 6-j, 6-k |
| Lattice and curvature | Regge calculus (4D simplices) | A2, 6-l |
| Massless fakeon | VP Definition (Assumption H2), preserves Ward identities. The real-world fakeon prescription does not make massless fields fakeons (long-range causality violation, Anselmi 2021). VP accepts this violation (14.3 advanced echo). Point of divergence from reality | 2-c, H2 |
| Energy of vanished space | Tachyon matter by default (reclamation/release selection via 4-f) | 1-g, 4-f |
| Released energy | Three-way choice by the designator | 4-f |
| Place of thermodynamics | Dimension between 3 and 4; ε in other domains is a domain design value, whereas ε of the base space is a constant of ① | A5, 9.3 |
| δ_S = 0 | Irreversible processes halt, freezing (living organisms freeze in shape, Assumption H30; structures bound solely by dispersion forces disperse) | S-4, H30 |
| Smoothness | Absence of VP. VP occupancy follows couplings, and fields attached to switchless couplings are cleared by emptying | 6-n, 14.5 |
| Domain collisions | On the same layer, enforcement authority prevails. Across layers, primitive-layer edits descend and the refined layer cancels them using countering authority and spare cognitive capacity | 7-9 |
| Dimension of the cubic law | General form 2^(D_s(n₁+n₆)) (large-n approximation). Factor of 8 in 3D when comprehension is sufficiently large. "Cubic" refers to the lattice geometry | 7-3, 1.1 |
| Error of the cubic law | Approx. D_s·2^(−n) per parenthetical factor | 7-3 |
| Entropy capacity | Spatial cells are counted with D_s, thermal degrees of freedom with d_S. Capacity is an upper bound while actual entropy scales with volume (holographic principle conjecture: at most the Bekenstein-Hawking value; 7-10 gives a horizon example) | S-6 |
| VP fundamental length | ℓ_VP = a_VP = ℓ_P | 7-2 |
| Received comprehension | No upper bound and no decay as long as the source exists | 7-6″ |
| Layers | Primitive layer (UV) and refined layer (IR); edits flow strictly top-down | 6-o, Theorem 9 |
| Hardcoding and fine-grained manipulation | Emerges from universality | 6-p |
| Cognitive load | (domain description length + constant-holding term) × refresh frequency; anything not cognized is inactive | 7-10 |
| Load of the Prime Designator | Infinite because the constant-holding term K_hold is incompressible. K_hold attaches only to the one who sets the constants | 7-10, 7-11 |
| Gravity of switch-off cost | Not a gravitational source. Gravitates only upon release. A special case of the Ledger Principle | 3-h, 3.2 |
| Multiple worlds | Infinite capacity, active only as far as cognition holds, management energy virtually zero | 14.6 |
| Lattice fermions | Doubler-free operator satisfying the Ginsparg-Wilson relation (overlap operator). The price is exponential locality. Application to the full Standard Model is an assumption | 5-h, H17 |
| Information-theoretic version of layer unidirectionality | Data processing inequality. Includes noisy refinement and multi-stage refinement; no distinguishability can be created from nothing | Theorem 9, Appendix G |
| Scope of machine verification of the Menger sponge dimension | Exact equality (= ln 20 / ln 3), including volume 0 and area ∞. Lower bound via ternary-grid counting. Identifying the Menger sponge as the geometry of a primitive-layer domain is a VP Interpretation | 13.1, 13.3, Appendix G |
| Lattice dimensionality | 4D spacetime lattice discretizing time as well. Time spacing = spatial spacing (t_P in the refined layer) | A2, H16 |
| Lattice dispersion relation | sinh in the time direction, sin in the spatial directions | 6-j |
| τ_Ω and flatness | Ledger separation. τ_Ω is on the ledger; the gravitating vacuum energy is an integration constant ρ_vac^Ω chosen by the designator (inspired by unimodular gravity). Flatness (ρ_vac^Ω = 0) is selectable whenever ρ₀ ≤ 0 | 3.2, 6-e, H15, H28 |
| Which energies gravitate | Ledger Principle. Constant vacuum-type pieces (the 3-form field-strength piece in the gravity sector enters ρ_vac^Ω rather than the ledger, Assumption H28) and the VP reservoir stay on the ledger; transactions occur solely via pair creation in ⑤ and enforcement in ⑦ (all Division ⑦ operations) | 3.2, H15, H28 |
| Tachyon equation of motion and contents | Source term (V′/τ_Ω)𝓛_SM. The tachyon and contents exchange energy and their sum is conserved | 1-3, 1-d |
| VP of gravitons and tachyons | Graviton VP (the force component) cannot be switched off and follow the contents. What Weyl specification acts on are free gravitational waves, which are contents. Tachyon VP follow enforcement authority. The only virtual-particle species remaining in an emptied domain are ghosts (Assumption H29). The 3-form field strength is not a VP to be cleared but remains as a background value (Assumption H28) | 6-n, 1-a, H5 |
| τ_Ω and switches | τ_Ω is a design value fixed by the VP reservoir reference state (masses at σ_H = 1) and is independent of switches. The shifted residual vacuum value inside the domain due to switches stays on the ledger | 6-e, 6-k |
| Multiplier per bit of comprehension in the refined layer | Because resolution always saturates at the Planck length, the factor of 8 (when comprehension is sufficiently large) comes solely from n₁ | 7-3 |
| Block-spin analogy | Structural similarity. Discarding cells is closer to decimation | 13.1 |
| ε of the base space | A random real number observationally indistinguishable from 1. ε = 1 is the limit excluded by A5 | 9.3, Theorem 8 |
| Weyl specification | w_s ∈ {0, 1}, requires enforcement authority. The designator sets only the free part of the Weyl tensor while consistency conditions fix the matter part. Matter entering a Weyl-specified domain does not break the solution. Emptied domain and white space: w_s = 1; base space: w_s = 0 | 1-a, 6-n, Theorem 8 |
| VP of switchless couplings | VP of fields attached to switchless couplings (such as the weak force and Yukawa couplings) are cleared solely by emptying b_s (requiring enforcement authority). Field-by-field occupancy table | 6-n (occupancy table), Ch. 12 (b_s in settings) |
| Jurisdiction of the thermodynamic dimension | Irreversibility belongs to ⑥; inclusion δ_S and value ε belong to ①. Manipulating δ_S requires n₁ ≥ 1 and enforcement authority (7-4) | 9.3, 7-4 |
| Two symbols for the tachyon field | φ̃_T (dimension of length) in the Sen action and canonical field φ_T. Near the hilltop, φ_T ≈ √τ_Ω φ̃_T | Ch. 3, Appendix B |
| Scope | Covers only space and domains, the designators who specify and manipulate them, and devices built by science and technology. Other abilities and unexplained phenomena are separate phenomena | 0.5 |
| Layer-nesting equation | Deleted, together with its bidirectionality theorem and the 4 information-theoretic theorems in Appendix G | 0.5 |
| Sign of the c-theorem | c_UV > c_IR. The inequality was inverted prior to v1.8 (corrected in v1.8) | 6-m |
| Maxwell equations and charge conservation at σ_off = 0 | d⋆F = σ_off ⋆J. Charge conservation holds for all combinations by Noether's theorem | 2-1, 2-a |
| Decomposition of the retarded solution | Time-symmetric part (σ_off) and radiation field (σ_on). Dirac decomposition (classical label; switch-off limits in 2-c and 2-c′) | 2-h |
| Basis for "a copy cannot be the original" | No-cloning theorem. The CPT mirror is the basis for "if positive, then negative" | Theorem 3 |
| Base space a = 0 | Holds under the asymptotic safety assumption | Theorem 4, H18 |
| Division constants and κ | C₁ consists of the base space's τ, ε, floor value ρ₀, and ξ. κ is not a constant of any division. Design values of other domains (τ_Ω, ε, ρ_vac^Ω, q_Ω, settings) are not constants | 10.1, 7-6′ |
| Graviton VP | Same criterion as photons. The force component cannot be switched off and follows the contents | 6-n, 1-a |
| Where a domain sits | Placed in overlap on a parent space. The parent space of a refined-layer domain is the base space | 3.3 |
| Crossing a wall | Incorporation. Unit is the atomic cell. Only what both sides permit crosses. No gradient or potential-energy cost at a VEV step (real-world real-scalar model estimate in 3.3) | 3.3, H20 |
| Principle of sheet-cutting | The sheet is a tachyon kink. Cost is proportional to area and independent of thickness. 𝒯_Ω ≈ 4.0 × 10¹⁰ J per m² (14-a) | 1-i, 14.2 |
| Value of τ_Ω | Domain design value. For refined-layer domains, Δρ_H/(π√2) ≈ 5.6 × 10⁴⁴ J/m³ | 6-e, H19 |
| Menger sponge domain of a designator without enforcement authority | A space made solely of walls (volume 0, area ∞), so there is nothing to hold. Wall tension and energy vanish in the limit of cell size going to 0 | 7-5, 13.3, H31 |
| Bulk and walls | A bulk must be held by enforcement authority, and the wall enclosing the bulk (half-kink) is held together with it. For a sheet, cognition fixes its edges and crease lines as boundary conditions, so in the equilibrium shape determined by those boundaries (flat if the boundary lies in one plane) it stands by cognition alone. A sheet bent away from that shape must be held while in use | 7-5, 1-i, H31 |
| Inversion of the tachyon hilltop | Occurs when 𝓛_SM > τ_Ω. Prevented by pair creation in ⑤ (when the electric field builds up more slowly than the pair-creation screening timescale) | 1-3, 5-2 |
| If switch-off cost gravitated | Black hole from outside, inflation inside | 3-h |
| Thought at δ_S = 0 | Living organisms freeze in shape and halt. Reversible circuits can compute while blank memory remains | S-4, H30 |
| Real-world basis for the thermodynamic dimension | Addition of the thermal circle (compactified Euclidean time). Distinguished as ε being a design value in other domains and a constant of ① in the base space | S-2, 0.4 |
| Heat in dark mode | Near-field heat transfer remains | 2-e, Ch. 12 |
| Details of combinations #3 and #7 | Weak force approx. 8 million times stronger, pion disappearance, weakened nuclear binding | Ch. 12 |
| Symbol for refresh frequency | Changed from ν_s, ν_j to f_s, f_j (avoiding clash with VP occupancy ν_f) | 10.2, Appendix A |
| Physics of enforcement | Holding is refreshing from outside the domain. Lifetime is δt / ln cosh(δt/t_g). If refreshing is slower than the growth time, holding fails (t_g scale, approx. 1.66 t_g to 1/e). No anti-Zeno regime | 7-12, H22 |
| Cost of holding a bulk | Proportional to the number of spacetime cells held. The wall enclosing the bulk is held together with it and included in the cost. Does not apply to equilibrium-shape sheets fixed by edges and crease lines (H31) or to worlds | 7-12, 6-a, H31 |
| Why a cognizer inside a domain cannot enforce | Refresh interval cannot be shorter than one time cell. Lifetime is at most approx. 4.3 time cells (from the second equation of (7-12); approx. 4.55 by direct 1/e definition) | Theorem 11 |
| VP of a held tachyon | ν_T = 0 is the infinitely rapid refresh limit. In the homogeneous mode, sinh²(δt/t_g) quanta (relative to the upright oscillator ground state) build up and are cleared between refreshes | 6-n, 7-12 |
| Cognitive load and energy | Λ ≤ 2E/(πħ). Reading each mode as reset once per half-period, the sum of per-mode zero-point energy magnitudes of the vacuum (the net signed value is −∞, N_B − N_F = −62) equals the load of the Prime Designator | 7-13, H23 |
| Four kinds of space | Base space (has interior, eternal, pays infinity), refined-layer bulk domain (has interior, while held), refined-layer sheet domain (no interior, eternal, cognition only), Menger sponge domain (no interior, zero cost). Invariant ratio ln 20 / ln 27 | 13.3, 13.4, H25 |
| How to block sheet-cutting | Oppositely oriented sheet only. Pair annihilation releases 8.0 × 10¹⁰ J per m² | 14.7 |
| Mechanism selecting vacuum energy | 3-form charge on the wall (Assumption H28). Selectable values satisfy ρ_vac^Ω ≥ ρ₀ | 3.2, H28 |
| Intermediate switch values | Used only by refined-layer designators. Switches multiply the variables written in the Master Equation (④ acts on the lattice-scale coupling g_s, σ_H on the VEV v, σ_on and σ_off on the full 2-point function); only ④ requires conversion. Specification is made by outcome. Precision is set by comprehension | 12.1, Theorem 12, H24 |
| Dimming coefficient of ④ | C_Ω = 2π/(9 α_s(π/a_s)), approx. 37.5 in refined-layer domains. β₀ is the low-energy value 9 | 12-c, 4-1, 4-b |
| Gradient force | a = −c²∇ln m. Means of creating "down" in white space | 12.2 |
| Sensations near a domain | Chill, wind, anechoic silence, advanced echo | 14.3 |
| Config ID | Base space 127, emptied-domain default 0. Catalan-Mersenne ladder | 1.2, Ch. 12 |
| Unit of incorporation | Atomic cell (Voronoi; Wigner-Seitz in a monatomic Bravais-lattice crystal). Determined by the position of the nucleus, and a sheet captures one layer of cells (−a_cell/2, a_cell/2]. Approx. 1.9 × 10¹⁹ cells per m² of steel | 3.3, H20 |
| Quantum prescription for σ_off = 0, σ_on = 1 | Switch applied to the full 2-point function. Force between static charges vanishes to all orders, light scattering remains, at the cost of microcausality. Second-order residuals cannot bind atoms | 2-c′, H26 |
| Microscopic rule for δ_S = 0 | Mean field (TDHF in the quantum regime, Vlasov in the classical limit). Shapes maintained by mean-field and exchange terms survive (structures bound solely by dispersion forces disperse; living organisms freeze in shape, Assumption H30), while thermalization and completion of reactions halt. Spreading is reversible | S-4, H27, H30 |
| Allowed window for τ_Ω | approx. 10³⁵ J/m³ < τ_Ω < approx. 1.3 × 10⁷⁴ × (1 km/R) J/m³ (a bulk-domain wall is a half-kink with tension 𝒯_Ω/2). The Planck scale lies outside the window. The reference value is chosen from the scale of the m⁴ residual and 𝒯_Ω = Δρ_H ℓ_P | 6-e |
| Numerical values for gluon cuts | Based on one layer of atomic cells: approx. 1.6 × 10¹¹ J per m² (approx. 38 tons of TNT), and approx. 2.2 mg of dust for an existence cut. The older value 7.0 × 10¹⁰ J approximated one layer as 0.1 nm | 14-c, F.7 |

**Remaining design open questions: none.** Assumptions not yet proved or completed in reality are noted in the Status column of Appendix D, and uncalculated or uninvestigated points are noted in their respective sections.

**Revision history**: 1.0 (2026-10-18) Initial draft. 1.1 (2026-10-20) Added layers (6-o, 6-p), oracle access (7-6″), layer-collision equation (revised 7-10), cognitive load (7-11), Prime Designator incompressibility (7-12), Theorems 11 and 12, gravitational decoupling (3-h), entropy capacity (S-6), general-dimensional cubic law and error expression (7-3), fundamental length = Planck length (7-2), placement and activation of multiple worlds (14.7), Appendix F, and Appendix G (4 Lean machine-verified theorems). Discarded the "borrowed-bit depletion" assumption (decay formula). 1.2 (2026-10-20) Expanded Appendix G to 20 theorems (doubler count and chirality, mass-cancellation condition, k = 6 self-product dimension, halting problem, information-theoretic version of layer unidirectionality, bidirectionality of layer nesting). Corrected doubler chirality ratio ("half opposite" → "among 15 doubler species, 8 opposite and 7 same", 14-e, 5-h). Added the information-theoretic version of Theorem 11 with the data processing inequality, and the zero-information point of 7-9. Removed proper nouns from Appendix G identifiers. 1.3 (2026-10-20) Appendix G batch 5 (27 theorems, 47 cumulative): machine-verified Menger sponge Hausdorff dimension ≤ ln 20 / ln 3, 3D volume = 0, and 20 retained cells. Expanded 13.1, 13.3, Ch. 15, and References. 1.4 (2026-10-20) Appendix G batch 6 (28 theorems/instances, 75 cumulative): machine-verified Menger sponge Hausdorff dimension = exactly ln 20 / ln 3 (lower bound added) and 2D area = ∞. 1.5 (2026-10-23) Unified the lattice as a 4D spacetime lattice discretizing time as well (A2, 0.2, 0.4, 1.1, 5-h, 6-a, 6-j, 6-l, 7-2, 7-3, Appendices A, B, C, G), replacing the dispersion relation with the time-direction sinh form. Introduced the Ledger Principle (3.2): resolved via ledger separation the conflict that an emptied domain could not be flat if τ_Ω generated curvature, and unified the gravitational treatment of switch-off cost, vacuum residuals, the VP reservoir, and tachyon matter under one rule (inspired by unimodular gravity, Assumptions H15 and H16). Added the source term to the tachyon equation of motion (1-3, 1-d). Restricted mass coupling and pairwise annihilation to opposite-chirality doublers while leaving same-chirality doublers as independent excitations (14-e–14-g). Expanded graviton and tachyon VP (6-n), τ_Ω and switches (6-k), entropy capacity vs. actual entropy (S-6), base-space ε (Theorem 8, S-2), per-bit multiplier in the refined layer (7-3), and the block-spin analogy (13.1). Added the missing (6-i) cross-reference, corrected the section number in Appendix G batch 1 code comments to 13.3, and stated the verification scope of Appendix G. 1.6 (2026-10-25) Checked 18 external-review items against the text and cited literature, adopting only valid points. Introduced Weyl specification w (1-a): split the Weyl tensor into matter and free parts with the designator setting only the free part, resolving the nonexistence of solutions when matter entered a Weyl-specified domain (4.1, 1-b, 4.3, gravitons in 6-n, Theorem 8, Ch. 12). Introduced emptying b (6-n): specification for clearing VP of fields on switchless couplings, plus a field-by-field occupancy table. Added the constant-holding term K_hold to the cognitive load equation (7-11, 7-12). Unified jurisdiction of the thermodynamic dimension (irreversibility in ⑥; δ_S and ε in ①) and added δ_S, w, and b to the authority equation (0.3, 2.1, 2.3, 6-m, 6-i, 9.3, 7-4). Updated doubler mass 2kr/a (5-h, 14-d), cross-mass-term interpretation (14-f), separation of the Sen-action field φ̃_T and canonical field φ_T (Ch. 3, 1-3, 1-d, 1-f, 1-g, Appendices A and B), the m²Λ² cutoff piece and definition of switch-off cost (6-k), distinction between spherical mode count and cell count (6-a), handling of n₆ = 0 in 7-2 and domain of applicability of 7-3, self-comprehension notation in 7-6, bases and symbols for Theorems 1–5 and 8, 13× in 14-a, 15× in F.2, h in (3-a), three evidence tags, and the Hutchinson DOI and Hoelbling spelling. Renumbered Ch. 14 equations consecutively from (14-d). 1.7 (2026-10-26) Restricted the scope of VP to space and domains, the designators manipulating them, and devices built by science and technology (0.5). Deleted lattice doubler theory (former 14.6), the layer-nesting equation (former 7-9), bidirectionality of layer nesting (former Theorem 9), and necessity of doublers (former Theorem 10). Replaced lattice fermions with the Ginsparg-Wilson formulation to eliminate doublers (5-h, Assumption H17). Renumbered equations 7-10–7-12 to 7-9–7-11, Theorems 11–12 to 9–10, and 14.7 to 14.6 (numbers in earlier revision entries refer to their respective versions). Removed 7 theorems attached to deleted sections from Appendix G, bringing the total to 68. Updated the Decision Log and References. 1.8 (2026-11-10) Incorporated the verification report and external review (2026-11-10). Corrections: sign of the c-theorem (6-m), Maxwell equations at σ_off = 0 and charge conservation via Noether's theorem (2-1, 2-a), proofs of Theorems 2, 3, and 4 (no-cloning theorem, φ⁴ triviality and Assumption H18), list of division constants and scope of the inaccessibility theorem (10.1, 7-2, 7-6′), criterion for graviton VP (6-n, 1-a), gravity of switch-off cost (3-h), maximal symmetry (1-a), and product-space dimension (13.2). Additions: domains, parent spaces, and incorporation (3.3), walls and kinks (1-i), Dirac decomposition (2-h), wall charge (3.2), holding (7-12), cognition-energy exchange rate (7-13), Theorems 11 and 12, dimming and overdriving (12.1), gradient force (12.2), three kinds of space (13.4), properties of sheets (14.7), numerical coincidences (1.2), Assumptions H18–H25, and evidence tag [Derivation]. Fully replaced sheet domains (14.2) with tachyon kinks so cost scales with area and is independent of thickness (4.0 × 10¹⁰ J per m², keeping gluon cut at 7.0 × 10¹⁰ J). Specified τ_Ω as a domain design value with refined-layer reference value Δρ_H/(π√2) (6-e), string-length unit ℓ_s as the domain cell size (1-i), and the bulk/wall distinction in the maintenance equation (7-5). Expansions: contents value in the tachyon equation of motion and the safety valve of ⑤ (1-3), thermal circle (S-2, 0.4), reversible circuits (S-4), near-field heat transfer (2-e), details of #3 and #7 (Ch. 12), vacuum-energy coefficients and sign condition on τ_Ω (6-1, 6-e), and side effects of emptying (6-n). Symbols: renamed ν_s, ν_j to f_s, f_j. 1.9 (2026-11-12) Incorporated external review. Corrections: changed the unit of incorporation to the atomic cell (3.3, H20), and updated gluon-cut figures to a single layer of atomic cells (14-c, approx. 1.6 × 10¹¹ J per m², approx. 2.2 mg of dust for an existence cut). Additions: quantum prescription for σ_off = 0, σ_on = 1 (2-c′, H26) and mean-field rule for δ_S = 0 (S-4, H27). Expansions: allowed window for τ_Ω and basis for choosing the reference value (6-e). Added Appendix F.7 and four references. Copyedits: updated "unit is the atom" in the Decision Log to atomic cell, added citation of 2-c′ in Theorem 2, added new symbols to Appendices A and B, changed nuclear number density symbol to n_N, set the Prime Designator symbol in the equality of two infinities to 𝔄, and corrected the section number (14.3) and a grammatical particle in the Decision Log. 2.0 (2026-11-30) Incorporated Stage 1 literature verification and Stage 2 chapter-wide verification. Corrections: clearing and ghost exception in Axiom A1 (6-n, H10, H29), Landau-Lifshitz curvature convention and gravity-term sign (−R/(2κ)) in 0.2, 3-form kinetic term, wall-charge coupling term, ledger separation, pressure, no-edge condition, and ρ₀ condition (3.2, Assumption H28), distinction between bulk walls (half-kink 𝒯_Ω/2) and sheets (full kink 𝒯_Ω) with allowed-window upper bound (approx. 1.3 × 10⁷⁴ J/m³), macroscopic causality violation of massless fakeons (2-c, Theorem 2), time-symmetric part in (2-h) and classical limit in (2-c′), W/Z masses in (3-g) and Ch. 12 (approx. 28 and 32 MeV) and 1% Higgs-share range in (3-f) (VP Definition), strong-coupling notation in (4-2), energy source of pair creation in ⑤ (rest energy from the VP reservoir, kinetic energy from the field), scope restriction to the overlap operator and status of nonperturbative chiral gauge theories in (5-h), continuous-time cutoff vs. A2 lattice coefficients and absorption of logarithmic divergences into μ_R in (6-1) and (6-k), 3-form ghost ladder in (6-f), covariant gauge fixing and physical reality of ghosts in (6-h) and (6-n) (Assumption H29), marginal directions and bare-theory parameters in (6-p) and Theorem 12, dispersion-bound structure dispersal, organism shape preservation (Assumption H30), and single-particle conservation under TDHF in (S-4), classification of base-space ε, ρ₀ and other-domain design values including q_Ω (10.1, H9), error-accumulation assumption for ⑥ (7-2, H6), definition of the Higher Designator 𝔅 (7-8), overlapping-site rule for X_s = X_t = 0 (7-9, 14.1), reference state in (7-12) and per-mode zero-point energy magnitudes in (7-13), Ch. 12 (12-c) weight at 5% dimming (approx. 1/37), switch attachment locations, white space (w_s = 1, curvature from light), and momentum non-conservation of the gradient force, Ch. 13 full-kink sponge surface, four kinds of space (sheet-domain row added), and primitive-edit budget (mode count), and Ch. 14 dark-mode wind, same-orientation sheets, electromagnetic cuts, skin-chill conditions, tags, plus consistency edits across Ch. 15, Ch. 16, and Appendices A–F. Additions: Assumptions H28–H34 (wall charge, reality of ghosts, organism preservation at δ_S = 0, cognitive boundary fixing H31, primitive-layer sheet inversion H32, front/back of edged sheets H33, and extended-space boundary incorporation and detachment H34). Expansions: added references (Anselmi 2018, Lamoreaux 1997, Weinberg 1979, Planck 2018 VI, Kaplan 2024, Kadoh & Kikukawa 2008) and completed bibliographic details and DOIs.

---

## 16. References

| Topic | Source |
|---|---|
| Sen's conjecture | [Fuchs & Kroyter, Analytical Solutions of Open String Field Theory](https://arxiv.org/abs/0807.4722) |
| Rolling tachyon, tachyon matter | [Sen, Tachyon Matter (2002)](https://arxiv.org/abs/hep-th/0203265) |
| Tachyonic fields do not transmit superluminal signals | [Aharonov, Komar & Susskind, Superluminal behavior, causality, and instability, Phys. Rev. 182, 1400 (1969)](https://inspirehep.net/literature/55316) |
| Fakeons, issues with the principal-value propagator | [Anselmi, The quest for purely virtual quanta (2020)](https://arxiv.org/abs/2001.01942) |
| All-order perturbative unitarity of massive fakeon models | [Anselmi, Fakeons and Lee-Wick models, JHEP 02 (2018) 141](https://arxiv.org/abs/1801.00915) |
| Fakeon prescription = threshold removal; massless fields are not made fakeons (long-range causality violation, Section 12) | [Anselmi, Diagrammar of physical and fake particles (2021)](https://arxiv.org/abs/2109.06889) |
| Worlds without the Higgs | [Quigg & Shrock, Gedanken Worlds without Higgs](https://arxiv.org/abs/0901.3958) |
| Most visible mass comes from QCD | [Quigg, Higgs Bosons, Electroweak Symmetry Breaking, and the Physics of the Large Hadron Collider](https://arxiv.org/abs/0704.2045) |
| Interpretation of the Casimir effect | [Jaffe, The Casimir Effect and the Quantum Vacuum](https://arxiv.org/abs/hep-th/0503158) |
| Vacuum energy in cutoff vs. dimensional regularization (Λ⁴ piece 1/3, m²Λ² piece −1/3, m⁴ log −1), Standard Model vacuum-energy shift estimate | [Koksma & Prokopec (2011)](https://arxiv.org/abs/1105.6296) |
| Fermion doubling, Nielsen-Ninomiya | [Hoelbling, Lattice QCD: concepts, techniques and some results (2014)](https://arxiv.org/abs/1410.3403) |
| Ginsparg-Wilson relation yields exact lattice chiral symmetry, and doubler-free models satisfying it (overlap operator) do not contradict the Nielsen-Ninomiya theorem | [Lüscher, Exact chiral symmetry on the lattice and the Ginsparg-Wilson relation (1998)](https://arxiv.org/abs/hep-lat/9802011) |
| Neuberger operator is exponentially local when gauge fields are sufficiently smooth at the cell scale | [Hernández, Jansen & Lüscher, Locality properties of Neuberger's lattice Dirac operator (1998)](https://arxiv.org/abs/hep-lat/9808010) |
| Lattice construction of chiral gauge theories: complete for Abelian groups and to all orders in perturbation theory; general nonperturbative non-Abelian construction remains open (constructions exist in restricted regimes) | [Golterman, Lattice Chiral Gauge Theories (2000)](https://arxiv.org/abs/hep-lat/0011027); [Kaplan, Chiral gauge theory at the boundary between topological phases, Phys. Rev. Lett. 132, 141603 (2024)](https://arxiv.org/abs/2312.01494) |
| Gauge-invariant, nonperturbative lattice construction of the Glashow-Weinberg-Salam model in the zero-U(1)-magnetic-flux topological sector | [Kadoh & Kikukawa, A construction of the Glashow-Weinberg-Salam model on the lattice with exact gauge invariance, JHEP 0805:095 (2008)](https://arxiv.org/abs/0709.3658) |
| Dispersion relation on a spacetime lattice (time-direction cosh form, equivalent to the sinh form) | [Berg & McDargh, On the energy momentum dispersion in the lattice regularization (2012)](https://arxiv.org/abs/1207.0320) |
| Unimodular gravity: trace-free equations are invariant under constant shifts of vacuum energy, cosmological constant is an integration constant, and setting its initial value by hand leaves the cosmological constant problem intact | [Jiroušek, Unimodular approaches to the cosmological constant problem (2023)](https://arxiv.org/abs/2301.01662) |
| Unimodular gravity permits gradient-form violations of energy-momentum conservation, whose contribution accumulates in the effective cosmological constant | [Josset, Perez & Sudarsky, Dark energy as the weight of violating energy conservation, Phys. Rev. Lett. 118, 021102 (2017)](https://arxiv.org/abs/1604.04183) |
| Chaitin's constant | [Barmpalias, Aspects of Chaitin's Omega](https://arxiv.org/abs/1707.08109) |
| Yang-Mills mass gap | [Millennium Prize Problems](https://en.wikipedia.org/wiki/Millennium_Prize_Problems) |
| Chicxulub impact energy | [Chicxulub crater (Wikipedia copy, Harvard EPS lecture material)](https://courses.seas.harvard.edu/climate/eli/Courses/EPS281r/Sources/KT-boundary/1-Chicxulub%20crater%20-%20Wikipedia,%20the%20free%20encyclopedia.pdf) |
| Dimension of self-similar sets (Moran equation, open set condition) | [Moran, Additive functions of intervals and Hausdorff measure, Proc. Cambridge Philos. Soc. 42(1), 15–23 (1946)](https://doi.org/10.1017/S0305004100022684); [Hutchinson, Fractals and self similarity, Indiana Univ. Math. J. 30, 713–747 (1981)](https://doi.org/10.1512/iumj.1981.30.30055) |
| Data processing inequality for KL divergence, undecidability of the halting problem | [Mathlib (leanprover-community/mathlib4), InformationTheory/KullbackLeibler/DataProcessing.lean](https://github.com/leanprover-community/mathlib4/blob/master/Mathlib/InformationTheory/KullbackLeibler/DataProcessing.lean) and other files in the same repository |
| Tachyon kink: zero thickness, finite tension, tension = ∫V dT (Eq. 2.13), vortex solutions | [Sen, Dirac-Born-Infeld Action on the Tachyon Kink and Vortex (2003)](https://arxiv.org/abs/hep-th/0303057) |
| Scaling limits of 4D φ⁴ and Ising models are Gaussian (non-interacting) | [Aizenman & Duminil-Copin, Marginal triviality of the scaling limits of critical 4D Ising and φ⁴₄ models, Ann. of Math. 194 (2021)](https://arxiv.org/abs/1912.07973) |
| Spectral dimension: 4 at large scales, 2 at short scales | [Ambjørn, Jurkiewicz & Loll, Spectral Dimension of the Universe (2005)](https://arxiv.org/abs/hep-th/0505113) |
| Short-scale dimension approx. 3/2, relation to asymptotic safety | [Coumbe & Jurkiewicz, Evidence for Asymptotic Safety from Dimensional Reduction in CDT (2015)](https://arxiv.org/abs/1411.7712) |
| False-vacuum bubbles exceeding critical size require an initial singularity (spherical symmetry, null energy condition) | [Farhi & Guth, An Obstacle to Creating a Universe in the Laboratory, Phys. Lett. B 183, 149 (1987)](https://inspirehep.net/literature/234505) |
| Bubbles larger than the horizon inflate inside and appear as black holes outside (magnetic monopole case, Reissner-Nordström exterior); Israel junction conditions | [Sakai, Nakao, Ishihara & Kobayashi, The universe out of a monopole in the laboratory? (2006)](https://arxiv.org/abs/gr-qc/0602084) |
| Near-field heat transfer: 8.4× the blackbody limit at 150 nm separation | [Bernardi, Milovich & Francoeur, Nature Communications 7, 12900 (2016)](https://doi.org/10.1038/ncomms12900) |
| Reversible computation | [Bennett, Logical Reversibility of Computation, IBM J. Res. Dev. 17 (1973)](https://www.cs.princeton.edu/courses/archive/fall06/cos576/papers/bennett73.html) |
| Observation of Zeno and anti-Zeno effects in an unstable system (1 μs interval suppresses decay, 5 μs interval accelerates it) | [Fischer, Gutiérrez-Medina & Raizen, Observation of the Quantum Zeno and Anti-Zeno Effects in an Unstable System, Phys. Rev. Lett. 87, 040402 (2001)](https://arxiv.org/abs/quant-ph/0104035) |
| Anti-Zeno effect is more ubiquitous than the Zeno effect, and the Zeno effect cannot be realized in radioactive decay | [Kofman & Kurizki, Frequent observations accelerate decay: The anti-Zeno effect (2001)](https://arxiv.org/abs/quant-ph/0102002) |
| Definition of effective decay rate and Zeno time | [Facchi, Nakazato & Pascazio, From the Quantum Zeno to the Inverse Quantum Zeno Effect (2001)](https://arxiv.org/abs/quant-ph/0006094) |
| Minimum time to evolve to an orthogonal state, πħ/(2E) | [Margolus & Levitin, The maximum speed of dynamical evolution (1998)](https://arxiv.org/abs/quant-ph/9710043) |
| Computational speed limit of a 1 kg computer (approx. 5.4 × 10⁵⁰ ops/s) | [Lloyd, Ultimate physical limits to computation (2000)](https://arxiv.org/abs/quant-ph/9908043) |
| Kinks are branes and anti-kinks are anti-branes (descent relations) | [Sen, Non-BPS States and Branes in String Theory (1999)](https://arxiv.org/abs/hep-th/9904207) |
| Different cosmological constants on the two sides of a brane | [Gomberoff, Henneaux & Teitelboim, Turning the Cosmological Constant into Black Holes (2001)](https://arxiv.org/abs/hep-th/0111032) |
| 3-forms and the cosmological constant, review of the Brown-Teitelboim mechanism | [Bandos, Farakos, Lanza, Martucci & Sorokin, Higher Forms and Membranes in 4D Supergravities (2019)](https://arxiv.org/abs/1903.02841) |
| Covariant formulation of unimodular gravity (3-form) | [Kaloper, de Sitter Space Decay and Cosmological Constant Relaxation in Unimodular Gravity with Charged Membranes (2023)](https://arxiv.org/abs/2305.02349) |
| Spatially varying coupling constants violate the equivalence principle | [Damour, The Equivalence Principle and the Constants of Nature (2009)](https://arxiv.org/abs/0906.3174) |
| Dependence of mass on the dilaton and its gradient as a force source | [Damour & Polyakov, The String Dilaton and a Least Coupling Principle (1994)](https://arxiv.org/abs/hep-th/9401069) |
| Catalan-Mersenne numbers | [Weisstein, Catalan-Mersenne Number, MathWorld](https://mathworld.wolfram.com/Catalan-MersenneNumber.html) |
| World average of the strong coupling α_s(m_Z) = 0.1179 ± 0.0009 | [50 Years of Quantum Chromodynamics (2022), arXiv:2212.11107](https://arxiv.org/abs/2212.11107) |
| Noether's theorem, no-cloning theorem (Wootters & Zurek, 1982), Dirac's retarded/advanced decomposition (1938), Matsubara formalism, Brown-Teitelboim mechanism (1987–88), Henneaux-Teitelboim (1989), squeezed vacuum (vacuum survival probability of an inverted harmonic oscillator), 1-loop running of the strong coupling and quark thresholds, Hamming(7,4) code, list of Mersenne prime exponents, surface-area formula of the Menger sponge, no-force condition between BPS branes, Bousso-Polchinski brane-charge quantization, von Laue's theorem (1911), Bach-Weyl solution | Textbook knowledge. The squeezed-vacuum formula was verified numerically, and the surface-area formula by counting cells for k = 0–3 |
| Other standard theories | Maxwell, Dirac, Higgs, Yang-Mills, Cornell, Schwinger, BRST, renormalization group, universality (relevant and irrelevant operators), Hausdorff measure, box-counting dimension, Bianchi identity, Regge calculus, Wilson-Fisher ε expansion, c-theorem, a-theorem, Landauer's principle, Bekenstein-Hawking entropy, Schwarzschild condition for a uniform sphere, relative computability, algorithmic randomness, Wick rotation, simplicial triangulation of hypercubes, holographic principle, wave equation for the Weyl tensor in weak gravity, separation of the retarded solution and free radiation |
| Fakeons violate microcausality | [Anselmi, Fakeons, Microcausality and the Classical Limit of Quantum Gravity (2019)](https://arxiv.org/abs/1809.05037) |
| Stability of matter requires the Pauli exclusion principle | [Dyson & Lenard, Stability of Matter. I (1967)](https://doi.org/10.1063/1.1705209) |
| Phase mixing in a collisionless plasma is reversible (plasma wave echo) | [Gould, O'Neil & Malmberg, Plasma Wave Echo (1967)](https://doi.org/10.1103/PhysRevLett.19.219), experiment: [Malmberg, Wharton, Gould & O'Neil, Plasma Wave Echo Experiment (1968)](https://doi.org/10.1103/PhysRevLett.20.95) |
| Freshly cleaved mica surfaces carry electric charge (potential up to 1,000 V on surfaces cleaved in vacuum) | [Obreimoff, The splitting strength of mica, Proc. R. Soc. Lond. A 127(805), 290–297 (1930)](https://doi.org/10.1098/rspa.1930.0058) |
| Experimental measurement of the Casimir force (0.6–6 μm, 2-f) | Lamoreaux, Demonstration of the Casimir force in the 0.6 to 6 μm range, Phys. Rev. Lett. 78, 5–8 (1997) |
| Asymptotic safety (H18) | Weinberg, Ultraviolet divergences in quantum theories of gravitation, in General Relativity: An Einstein Centenary Survey (Hawking & Israel eds., Cambridge Univ. Press, 1979), 790–831 |
| Cosmological parameters (Hubble constant, etc., F.3) | [Planck Collaboration, Planck 2018 results. VI. Cosmological parameters](https://arxiv.org/abs/1807.06209) |

---

## Appendix A. Symbol Glossary

| Symbol | Meaning |
|---|---|
| Ω, Ω_s(t) | Domain (spacetime integration region); phase-space set cognized by designator s at time t, Ω_s(t) = {(x, k) : 𝒫_s(x, k, t) = 1} (7-1; the spacetime integration region Ω is its x-projection) |
| a, a_Ω, a_s | Spacetime lattice spacing (resolution); identical spacing in the time direction |
| Δt, E, E_s | Time duration (6-a), energy of a wave on the lattice (6-j; in 5-c, center-of-mass energy for pair production), mean energy of the designator system (7-13) |
| Λ | Momentum cutoff = π/a |
| φ_T, φ̃_T, V, 𝒱, τ, τ_Ω | Tachyon field (canonical field), tachyon field in the Sen action (length dimension), tachyon potential (Chapter 3; V_{qq̄} in 4-2 is the quark-antiquark potential), tension function, base-space tension (A3, 10.1), domain tension (6-e) |
| Θ_Ω | Support factor 𝒱/τ_Ω |
| κ | 8πG |
| R_μνρλ, 𝕋, 𝒲, S | Riemann curvature (curvature conventions in 0.2), Superior tensor, Weyl part, Schouten-type part |
| 𝒲^src, 𝒲^free | Matter part and free part of the Weyl tensor (1-a) |
| ⊙ | Kulkarni-Nomizu product |
| ξ, B_μν | Weyl coupling constant, tachyon Hessian |
| ρ_T, p_T | Energy density and pressure of the rolling tachyon |
| σ_on, σ_off, σ_H, σ_g | Switches |
| δ_S, d_S, ε | Thermodynamic dimension inclusion indicator, thermodynamic dimension, 4 − d_S (iε in 2-2 is a distinct 0⁺ infinitesimal) |
| ν_f, ν_grav, ν_T | VP occupancy of field f, VP occupancy of the graviton (site-by-site value), VP occupancy of the tachyon (1 for self-supporting walls and sheets) (6-n) |
| w_s, b_s, C(f) | Weyl specification (1-a), emptying (6-n), set of switched couplings involving field f (6-n) |
| T^Ω_μν, ρ_vac^Ω | Curvature-sourcing energy-momentum tensor, vacuum energy chosen by the designator (3.2) |
| H, v, μ, λ, μ_R | Higgs field, vacuum expectation value, Higgs potential constants (distinct from the spacetime indices μ, λ in 0.2), renormalization and reference scale (4-a, 6-2, 6-k, Theorem 12) |
| g, g′, θ_W, f_π | Electroweak couplings (g in √−g in Chapter 3 is the metric determinant; 1 g in 12.2 is the gravitational acceleration unit; g in the information-theoretic version of Theorem 9 is a measurable map), weak mixing angle, pion decay constant |
| g_s, α_s, τ_s, Λ_QCD | Strong coupling, strong coupling strength, string tension, QCD scale |
| N_B, N_F | Numbers of bosonic and fermionic degrees of freedom |
| Q_B, ℋ_phys, 𝓕_full | BRST charge, observable state space, full state space |
| β, g* | RG flow vector, fixed point |
| A_h, ε_h | Regge hinge area, deficit angle |
| D, γ_5 | Lattice Dirac operator, chiral matrix (5-h) |
| h | Real component of the Higgs field (3-a); Regge hinge in 6-l |
| n_i, n^lent, n^own, δ_i | Comprehension (the greater of self-comprehension n^own and comprehension received via oracle access n^lent; if there is no access, n_i = n^own), comprehension received via oracle access (no upper bound, no decay), self-comprehension, comprehension error |
| ℓ_P, t_P, ℓ_VP, a_VP | Planck length, Planck time (ℓ_P/c), VP fundamental length unit (= ℓ_P) |
| L_s, ℓ_cut | Layer, resolution floor of the layer |
| D_s | Domain dimension (box-counting dimension) |
| χ_s^(j), Δg_j, η_s | Countering authority, edit descending from the primitive layer, cancellation error |
| Λ_s, Λ_s^max | Cognitive load, cognitive capacity |
| K_hold | Description length of constants held by self-conception (7-10) |
| X_s, 𝒫_s | Enforcement authority, cognition predicate |
| K, I | Prefix-free Kolmogorov complexity (7-10, 7-11), mutual information |
| 𝔄, 𝔅 | Prime Designator, Higher Designator (a designator that conceives the Prime Designator and contains its description within its own description, 0.2, 7-8) |
| Y_k, D_k | Self-product space and its dimension |
| 𝒯_Ω | Tension of a sheet (full kink, including the surface of a Menger sponge), energy per unit area; a bulk wall is a half-kink and therefore has tension 𝒯_Ω/2 (1-i) |
| ℓ_s | String length unit measuring the tachyon field; equal to the cell size a_s of that domain, and ℓ_P in refined-layer domains (1-i) |
| f_s, f_j, δt | Refresh frequency, edit frequency of channel j, refresh interval 1/f_s (7-9, 7-10, 7-12) |
| t_g, t_Z | Growth time of the tachyon hilltop √2 ℓ_s/c, Zeno time 2ℓ_s/c (7-12) |
| t_Ω^life, V_1 | Lifetime of a bulk domain, reference volume 30√2π² ℓ_s³ (7-12) |
| A_νρσ | 3-form gauge field (3.2) |
| F_μνρσ, 𝔈 | 3-form field strength, field-strength magnitude (F_μνρσ = 𝔈√−g ε_μνρσ); belongs to the gravitational sector, lies outside Θ, and continues across the wall (3.2) |
| q_Ω, W | Wall charge and wall worldvolume; W is the lattice-cell face on which the tachyon kink lies; the designator chooses q_Ω (3.2, Assumption H28) |
| ρ₀ | Bare vacuum energy; floor value chosen by the Prime Designator, with ρ_vac^Ω ≥ ρ₀ (3.2) |
| 𝔈_in, 𝔈_out | Value of 𝔈 inside and outside the wall; 𝔈_in = 𝔈_out − q_Ω (3.2) |
| r_g, C_Ω | Dimming ratio of ④ (ratio of confinement scales), dimming coefficient 2π/(9α_s(π/a_s)) (12-c) |
| A_k | Dimension of the ambient space in which the self-product space sits (13.3) |
| W_I, R_I, n_N | Atomic cell, position of nucleus I, nuclear number density (3.3) |
| a_cell, x₀, n̂ | Thickness of one layer of cells n_N^(−1/3), a point on the midplane of the sheet, unit normal in the direction of sheet propagation (3.3) |
| Δ^Ω, Δ^off-pole | Switched photon propagator (bare propagator in (2-2), full 2-point function in (2-c′)), and its off-pole remainder after subtracting the absorptive pole piece −πg δ(k²) (principal-value piece and electron-pair continuum) (2-c′) |
| f, V[f] | Phase-space particle distribution, mean potential generated by f (S-4); distinct from the frequencies f_s, f_j |
| ρ_ew, ρ, ρ̂, h_HF, I_coll | ρ parameter (rho parameter) ρ_ew = m_W²/(m_Z² cos²θ_W) (3-b), mass density (3-h), single-particle density matrix (S-4), Hartree-Fock Hamiltonian, collision term (S-4) |
| c_N | Dimensionless coefficient of the confinement share σ_g c_N Λ_QCD in the nucleon mass (3-f) |
| 𝒢^a, r_b, m_eff | Color Gauss-law operator (4-c), string-breaking distance (4-d), effective mass of the newly created quark (4-d) |
| s, t | General designators (0.2, Chapter 10) |
| 𝒮_Ω, 𝓛_SM, 𝓛_gh, 𝓛_eff | Action of domain Ω, Standard Model Lagrangian density, gauge-fixing and ghost Lagrangian density (Chapter 3), effective Lagrangian density (5-d) |
| g_μν, R, R_μν, G_μν | Metric tensor, scalar curvature, Ricci tensor, Einstein tensor (Chapter 3, Chapter 4) |
| T_μν, T^cont, T, T̂_μν, T^(T), T^(SM) | Energy-momentum tensor, contents share, trace g^μν T_μν, augmented energy-momentum tensor (1-2), tachyon share, Standard Model share (1-d) |
| ℙ_W, 𝒲[φ_T], m_T | Weyl projection operator, tachyon Weyl source (1-a), tachyon mass parameter (1-f, 7-12) |
| Q, q, e | Conservation-violation scalar function in unimodular gravity (3.2; Q in 4-a is the energy scale), electric charge (Chapter 3, 5-3), elementary charge (5-2, 10.1) |
| 𝓔, 𝓑, 𝓔_c, F_μν, A_μ, J, j | Electric field, magnetic field (1-3, 5-2), Schwinger critical electric field (5-2), electromagnetic and gluon field strength (2-1, 4-1), gauge potential (2-1, 4-1), current 4-form (2-1), current density (2-d) |
| PV, ℳ, G_ret, G_adv, σ_SB, T, E_C, A, ℓ | Cauchy principal value (2-2), scattering amplitude (2-c), retarded and advanced Green's functions (2-d), Stefan-Boltzmann constant, temperature (2-e), Casimir energy (2-f), plate/sheet area (2-f, 14-a), separation / distance (2-f) |
| A_μ^a, T^a, D_μ, Γ_pair, B, L, P_vac | Gluon field, SU(3) generators, covariant derivative (4-1), pair-production rate (5-2), baryon number, lepton number (5-a), vacuum decay probability (5-d) |
| m_H, m_W, m_Z, m_f, y_f, m_e, α, r_B, R_crit, G, Δρ_H | Higgs, W, Z, and fermion masses, Yukawa coupling, electron mass, fine-structure constant, Bohr radius, critical radius, gravitational constant, Higgs vacuum energy difference (Chapter 3, Chapter 6) |
| n_f, β₀, V_{qq̄} | Number of active quark flavors, 1-loop beta-function coefficient (4-a), quark-antiquark potential (4-2) |
| N_site, N_mode, ρ_VP, ρ_ct, ρ_VP^Ω, ξ_corr, V_Ω | Number of lattice sites, number of modes (6-a), VP, counterterm, and domain vacuum energy densities (6-1, 6-e, 6-n), correlation length (6-c), 3D volume of the domain (6-n) |
| 𝒪_phys, Δ_𝒪, ω_k, ω_{f,k}, g_i, c, c̄, Obs, Exist | Physical observable, scaling dimension (6-d), mode frequency (6-1, 6-n), list of coupling constants (6-2), ghost and antighost fields (6-f), observation and existence predicates (Chapter 11) |
| σ_c, S_th, ν_c, c_UV, c_IR | Switch value attached to coupling c ∈ C(f) (6-n), thermodynamic entropy (S-4), Ising critical exponent (S-2), ultraviolet and infrared central charges (6-m) |
| x, k, x_s, R_s, N_Ω, N_VP, Ctrl, Δ_j^res, Λ_s^stalemate, Λ_s^dom, C_i | Spacetime coordinates, wavenumber / momentum, designator position, domain radius (7-2), accommodated site count (7-3), VP site count (6-a), authority predicate (7-4), residual edit (7-9), stalemate and domain cognitive loads (7-9), constants of Division i (10.1) |
| D_KL, C(μ_R), Λ_QCD^Ω, 𝐚, 𝓗^s, E_k^wall, E_cut, d, u | Kullback-Leibler divergence (Theorem 9), dimming coefficient at scale μ_R (Theorem 12), domain QCD scale (12-c), acceleration vector (12-e), s-dimensional Hausdorff measure (13.3), k-stage sponge wall energy (13.3), sheet-cutting energy (14-a), layer thickness (14.2), world index (14.6) |

## Appendix B. Dimensional Analysis

The exponent n of the mass dimension [M]ⁿ in natural units.

| Quantity | Mass dimension | Remarks |
|---|---|---|
| Coordinate x | −1 | |
| g_μν, σ, Θ, g_s, α_s, α, λ, ν_f, q, e, n_f, β₀, c_N, ρ_ew | 0 | Dimensionless |
| R, R_μν, G_μν | 2 | Curvature tensors |
| κ | −2 | [𝕋] = 4 |
| T_μν, 𝕋, S, V, 𝒱, τ, τ_Ω, ρ_vac, ρ₀, Δρ_H, 𝒲, 𝒲^src, 𝒲^free, ρ_T, p_T, 𝓛_SM, 𝓛_gh, 𝓛_eff, Q (3.2), ρ_VP, ρ_ct, ρ_VP^Ω, Γ_pair, P_vac, ρ (mass density) | 4 | Energy density, mass density, pair-production rate per unit spacetime volume (Q in 4-a has dimension 1; single-particle density matrix ρ̂ has dimension 0) |
| φ_T | 1 | Canonical field |
| φ̃_T | −1 | Field in the Sen tachyon action term (Chapter 3); measured in length units so that ∂φ̃∂φ̃ is dimensionless; near the hilltop φ_T ≈ √τ_Ω φ̃_T (dimensions match since [τ_Ω] = 4) |
| B | 3 | |
| ξ | −2 | |
| H, v, μ, μ_R, m, m_T, m_eff, Λ, Λ_QCD, f_π, A_μ, E, E_s, ω_k, V_{qq̄}, D_μ | 1 | Energy, mass, and momentum scales (Q in 4-a also has dimension 1) |
| D | 1 | Lattice Dirac operator (5-h) |
| ψ | 3/2 | |
| 𝓔, 𝓑, 𝓔_c, F_μν | 2 | Electromagnetic and gauge field strengths |
| τ_s | 2 | |
| a | −1 | |
| n, δ, X, 𝒫, χ, D_s, D_k, w_s, b_s, δ_S, d_S, ε, ν_grav, ν_T, N_Ω^(space), N_Ω^(th), K_hold | 0 | Dimensionless indicators, counts, and dimension numbers |
| f_s, f_j, Λ_s, Λ_s^max | 1 | Frequency, bits × frequency |
| ℓ_P, t_P, ℓ_VP, a_VP, ℓ_cut, R_s, r_b, Δt | −1 | Length and time (same dimension in natural units; Regge hinge area A_h has dimension −2) |
| 𝒯_Ω | 3 | Energy per unit area |
| ℓ_s, V_1 | −1, −3 | Length, volume |
| t_g, t_Z, δt, t_Ω^life | −1 | Time |
| q_Ω | 2 | Same dimension as 𝔈 since 𝔈_in = 𝔈_out − q_Ω; ½𝔈² is an energy density |
| A_νρσ | 1 | 3-form gauge field |
| F_μνρσ, 𝔈 | 2 | Field strength |
| 𝒢^a | 3 | Color Gauss-law operator (4-c) |
| r_g, C_Ω, A_k | 0 | Ratio, coefficient, dimension number |
| a_cell, R_I, x₀ | −1 | Length |
| n_N | 3 | Number density |
| n̂, f, ρ̂ | 0 | Unit normal, phase-space distribution (d³x d³p is dimensionless), single-particle density matrix |
| Δ^Ω, Δ^off-pole | −2 | Momentum-space propagator 1/k² |
| V[f], h_HF, I_coll | 1 | Energy, energy (= inverse time) |

## Appendix C. Symmetries and Conserved Quantities

| Division | Symmetry | Conserved or fixed quantity | Equation |
|---|---|---|---|
| ① | Diffeomorphism invariance | Energy-momentum (total including the ledger, 3.2; momentum is not conserved at boundaries fixed by cognition or in specified gradients, H31, 12.2) | 1-c |
| ① | 3-form gauge invariance | Wall charge q_Ω (only walls without edges carry charge) | 3.2, 1-i |
| ② | U(1) gauge | Electric charge | 2-a |
| ③ | SU(2)×U(1) (broken), custodial SU(2) (approximate symmetry, ρ_ew = 1 at tree level) | ρ_ew = 1 | 3-b |
| ④ | SU(3) color | Color neutrality | 4-c |
| ⑤ | CPT, B, L | Mirror pairs, baryon and lepton numbers | 5-a, 5-b |
| ⑥ | BRST, fixed-point scale invariance | Observable states, self-similarity | 6-3, 6-d |
| Spacetime lattice | Lorentz symmetry broken below a (including the time direction) | Restored in the continuum limit | 6-j |
| Lattice fermions | Ginsparg-Wilson chiral symmetry (ordinary chiral symmetry as a → 0) | No fermion doubling | 5-h |

## Appendix D. List of Assumptions

| # | Assumption | Status | Used in |
|---|---|---|---|
| H1 | Yang-Mills mass gap | Unproven in reality | 4-b |
| H2 | Extension of the fakeon prescription to massless gauge fields | VP Definition. In reality, the fakeon prescription does not treat massless fields as fakeons (long-range causality violation, Anselmi 2021); point of divergence from reality | 2-c, Theorem 2 |
| H3 | Extension of the multiplicative structure of the Sen action to the entire Standard Model | VP Extension. Matches the leading term of the Sen-action expansion in weak fields, and marks a point of divergence from reality in strong fields (the tension factor does not flip sign; open-string pair production diverges at the critical field) | Chapter 3, 1-3, 1-d, 3-1 |
| H4 | Counterterms completely remove Lorentz-violating pieces, as well as logarithmic divergences (m⁴ ln a absorbed into the scale μ_R) | VP Definition | 6-k, 6-e |
| H5 | Under Weyl specification (w_s = 1), the free part of the Weyl tensor equals the square of the tachyon Hessian; the matter part is fixed by the compatibility condition and selected as the solution with no incoming gravitational radiation at the domain boundary; the force piece of gravity cannot be switched off | VP Definition | 1-a, 6-n |
| H6 | Constant errors in ① accumulate proportionally to distance, and constant errors in ⑥ accumulate proportionally to site count | VP Definition | 7-2 |
| H7 | Real-number-fold self-product | VP Definition | 13.2 |
| H8 | Comprehension received via oracle access has neither an upper bound nor decay as long as the source exists (replaces the "borrowed-bit consumption" assumption of Version 1.0) | VP Definition | 7-6″ |
| H9 | ε of any other domain is a domain design value; ε of the base space is a constant of ① (A3) | VP Definition | 9.3 |
| H10 | VP occupancy can be zero | VP Definition; point of divergence from realistic quantum mechanics | 6-n, 7-12, Theorem 2 |
| H11 | The VP fundamental length unit is the Planck length | VP Definition | 7-2, 14.2 |
| H12 | Domains are divided into the primitive layer and the refined layer, and edits flow only from top to bottom | VP Definition, Reality-Inspired (6-m) | 6-o, 6-p, 7-9, Theorem 9 |
| H13 | Switch-off cost remains in the VP reservoir ledger and does not enter the energy-momentum of the domain (a special case of H15) | VP Definition | 3-h |
| H14 | Cognitive load equals (description length of held domains + description length of constants held by self-conception) × refresh frequency; the constant share attaches only to the agent that determines the constants | VP Definition, Reality-Inspired | 7-9, 7-10, 7-11 |
| H15 | Ledger Principle: only the contents and the designator-chosen vacuum energy ρ_vac^Ω source curvature. Field-generated constant pieces proportional to g_μν (τ_Ω, switch-off cost, constant shifts of vacuum residuals) and the VP reservoir are recorded in the ledger, and transactions between the ledger and the contents occur solely through creation drawing VP energy via ⑤ and enforcement via ⑦ (all Division ⑦ operations). At the instant of a transaction, (1-1) is re-solved with the post-transaction T^Ω, and the total including the ledger is conserved | Inspired by the virtual-particle vacuum of Axiom A1. Dropping the constant pieces is Reality-Inspired (unimodular gravity). The transaction itself resembles conservation violation in unimodular gravity, while separating the transacted share from curvature is a VP Definition and a point of divergence from reality | 3.2, 3.3, 1-c, 1-g, 1-i, 3-h, 4.3, 4-f, 6-e, 6-k, 7-7, 10.3, 14.4, Theorem 1 |
| H16 | The lattice time spacing equals the spatial spacing (isotropic spacetime lattice; t_P = ℓ_P/c in the refined layer) | VP Definition | A2, 5-h, 6-a, 6-j, 7-2, Theorem 11 |
| H17 | Fermions in the VP vacuum evolve under a doubler-free operator satisfying the Ginsparg-Wilson relation (the overlap operator), and this formulation holds for the entire Standard Model (including the left-handed weak force) | Established in reality for vector-like theories such as the strong force. A general nonperturbative construction of non-Abelian chiral gauge theories is not established in reality (the Glashow-Weinberg-Salam model has been constructed only in the topological sector with zero U(1) magnetic flux). That extension is a VP Definition | 5-h |
| H18 | The combined Standard Model plus gravity theory possesses an ultraviolet fixed point (asymptotic safety, Weinberg 1979); at that fixed point, the strong coupling approaches zero logarithmically (asymptotic freedom, VP choice) | Unproven in reality. Lattice quantum gravity results showing the short-distance spectral dimension decreasing from 4 to near 2 are discussed as circumstantial evidence. Many calculations incorporating gravity indicate that asymptotic freedom of non-Abelian gauge couplings survives or is strengthened, though this is not settled. If gravity altered the approach to a power law, primitive-layer edits would leave a finite multiplier in the refined layer and the ④ part of Theorem 12 would fail | Theorem 4, Theorem 8 condition 4, Theorem 12, 7-7 |
| H19 | τ_Ω is a domain design value. The string length unit ℓ_s equals the cell size a_s of that domain (ℓ_P in refined-layer domains). In refined-layer domains, τ_Ω = Δρ_H/(π√2) | VP Definition | 6-e, 1-i, 13.3, 14.2 |
| H20 | Domains are overlaid onto the parent space. The unit of incorporation is the atomic cell (judged by the position of the nucleus; unbound particles are judged by their own position; a sheet is one layer of cells). While within the decision width, the contents of an incorporated cell receive the midplane value of the sheet (Θ_Ω = 1) as support; the same holds for the portion of a cell protruding outside a bulk wall. The fields on the two sides of a wall are distinct fields; the wall passes only what both sides permit, and a step in the vacuum value carries no cost | VP Definition; point of divergence from realistic field theory | 3.3, 14.2, 14.3 |
| H21 | A sheet domain is a tachyon kink. A flat wall stands without holding (sheets with edges are governed by Assumption H31), and a charged infinite sheet moves when ρ_vac differs across its two sides (3.2). A bulk must be held by enforcement authority. The wall thickness is one cell | The kink solution is Reality (Sen, 2003); identifying it with a domain is a VP Definition | 1-i, 7-5, 13.3, 13.4, 14.2, 14.7 |
| H22 | Holding is a refresh performed from outside the domain that resets the tachyon to the hilltop. The reset state is, for each mode, the ground state of an upright oscillator with the same curvature magnitude. A single refresh acts across the entire domain and is not bound by the domain lattice or the speed of light | The Zeno effect and the survival probability of an inverted oscillator are Reality; this identification is a VP Definition | 7-12, Theorem 11, 6-n, 13.4 |
| H23 | Zero-point energy is counted by magnitude per mode (including fermions) as energy available for computation, and one refresh is counted as one operation; each mode is reset once per half-period | VP Definition. In reality, ground-state energy cannot be spent, and a refresh rewriting the same state does not require an orthogonal transition | 7-13 |
| H24 | Switches can take any real value ≥ 0. Refined-layer switches multiply the corresponding variable in the Master Equation: σ_g of ④ multiplies the lattice-scale coupling g_s, σ_H of ③ multiplies the vacuum expectation value v (held by enforcement authority, 7-4), and σ_off, σ_on of ② multiply the full 2-point function (2-c′). Only ④ requires conversion, and a refined-layer designator specifies the outcome (the effective-theory variable). Primitive-layer edits act on the parameters of the bare theory (6-o, Theorem 12). Momentum is not conserved along the gradient of a specified coupling profile, whereas energy is conserved if the profile is time-independent. Dimming precision is given by the comprehension error δ_j | VP Definition. That intermediate values exist only in the refined layer follows from Theorem 12. In reality, a dilaton is a dynamical field that absorbs recoil momentum; treating it as a fixed background gradient is a point of divergence from reality | 3.1, 12.1, 12.2, Theorem 2, Theorem 12 |
| H25 | Under a real-number-fold self-product, the dimension of the ambient space also increases by the same factor | VP Definition (extension of H7) | 13.3 |
| H26 | At σ_off = 0, σ_on = 1, the switch acts on the full photon 2-point function and retains only the pole at k² = 0; the second-order residual from exchanging two on-shell photons cannot bind atoms | Acting with the switch on the full 2-point function to keep only the pole is a VP Definition, and deleting the off-pole part (principal-value piece and electron-pair continuum) does not exist in realistic QED, marking a point of divergence from reality. That the force between static charges vanishes at all orders is a Reality Calculation. The magnitude of the residual has not been computed, and the claim that it cannot bind atoms is a VP Interpretation | 2-c′, Chapter 12, Theorem 2 |
| H27 | At δ_S = 0, contents evolve solely under the mean field and no new correlations are generated (in the quantum regime, particle-number-conserving TDHF: the incorporated many-body state is retained as is, and only the time-evolution generator is replaced by a sum of single-particle operators of the mean field h_HF[ρ̂]; in the classical limit, the Vlasov equation) | Both equations and their conserved quantities are Reality. In reality, TDHF is an approximation; taking it as exact dynamics is a VP Definition and a point of divergence from reality (independent of particle number; bindings arising solely from correlations, such as dispersion forces, are absent, S-4) | S-4, S-6 |
| H28 | Domain walls (including sheets) carry charge q_Ω under the 3-form gauge field. The 3-form belongs to the gravitational sector, lies outside Θ_Ω, and continues as a single field across the wall; its field-strength contribution enters the curvature-sourcing ρ_vac^Ω. The designator chooses q_Ω | The 3-form, brane-charge coupling, and Brown-Teitelboim mechanism are Reality. In reality, brane charge is a fixed constant of the theory; choosing it per wall is a VP Interpretation and a point of divergence from reality | Chapter 3, 3.2, 1-i, 6-n, Chapter 15 |
| H29 | VP chooses covariant gauge fixing and treats its ghosts as real (extension of A1) | VP Definition. In reality, ghosts are artifacts of the gauge-fixing scheme and are absent in axial gauge or gauge-unfixed lattice formulations; point of divergence from reality | A1, 6-h, 6-n, Chapter 12, Chapter 15 |
| H30 | In a δ_S = 0 domain, living organisms freeze in their intact form | VP Definition. Under realistic TDHF, dispersion-force contributions (base stacking, membranes, protein-core packing) are missing so this is not guaranteed; point of divergence from reality | S-4, Chapter 12 |
| H31 | A sheet set by cognition does not unravel on its own. Cognition fixes the edges and crease lines of the sheet as domain boundary conditions (zero stress and zero energy, referenced to the lattice rest frame). Momentum is not conserved at the fixed boundary while energy is conserved, and (1-1) is not enforced on those lines. The asymptotic mass of a held sheet is 𝒯_Ω A/c² | VP Definition, Reality-Inspired (fields confined by a static rigid wall). In reality, a finite brane shrinks in ~L/(2c) (a closed brane takes 1.3 to 1.6 times longer, and lattice barriers cannot stop it), and in general relativity struts supporting static bodies contribute to curvature (Bach-Weyl solution). VP cognition holds edges without struts and matches only the asymptotic weight to the von Laue (1911) result; this is a point of divergence from reality | 1-i, 1-c, 3.2, 7-5, 10.3, Theorem 1, 12.2, Chapter 13, 14.2, 14.6, 14.7, Chapter 15, Appendix C |
| H32 | A primitive-layer designator can flip the orientation of a sheet standing in the refined layer as a whole, but cannot bend it finely | VP Definition. Sheet orientation is a discrete topological quantity, which Theorem 12 (RG flow of coupling dimming) does not support. There is no corresponding mechanism in reality; point of divergence from reality | 6-o, 14.7 |
| H33 | The front and back orientation of an edged sheet is set by the designator when erecting it. When two sheets of opposite orientation overlap, they annihilate over the overlapped area (14-d), and the energy is processed via (4-f) | VP Definition. Because both sides of an edged sheet share the same vacuum floor, orientation is not topologically defined in reality; point of divergence from reality | 1-i, 14.1, 14.7 |
| H34 | A designator who has created an extended space can place its boundary across a target. The region inside the boundary is incorporated (3.3) and moves with the extended space, and separates along with it when the overlap is released. Because an extended space is not a domain (14.4), its boundary is not a domain-tachyon sheet but the rim of the overlap. If the target lies inside another designator's domain, Step 1 of 7-9 governs the judgment | VP Definition | 14.2, 14.4 |

## Appendix E. Correspondence with Reality

Values under the conditions of Theorem 8.

| Quantity | VP equation | Reality value | Status |
|---|---|---|---|
| Higgs mass | 3-a | ~125.25 GeV | Input |
| Higgs vacuum expectation value | 3-1 | ~246.22 GeV | Input |
| Bohr radius | 3-e | ~5.29 × 10⁻¹¹ m | Match |
| Schwinger critical electric field | 5-2 | ~1.32 × 10¹⁸ V/m | Theoretical value |
| Casimir energy | 2-f | Experimentally confirmed | Match |
| Higgs share of nucleon mass (share from summed quark masses) | 3-f | ~1% | Match |
| ρ parameter (rho parameter) ρ_ew = m_W²/(m_Z² cos²θ_W) | 3-b | Nearly 1 | Match |
| Asymptotic freedom | 4-a | Confirmed (2004 Nobel Prize) | Match |
| 3D critical exponent ν | S-2 | ~0.63 (first-order approximation 0.58) | Approximation |
| Vacuum energy | 6-1 | Observed value very small | VP: integration constant chosen by the Prime Designator, ρ_vac = ρ₀ + ½𝔈² (3.2, 7-7 auxiliary interpretation) |
| Fermion doubling | 5-h (absent even on the lattice via the overlap operator) | Not observed in continuous space | Match |

## Appendix F. Scale Reference Tables [Reality Calculation]

The switch-off costs in F.2 and F.4 and the sheet-tension series (F.6) are **the switch-off cost of ③ (3-d) assigned to that volume or to a single lattice-cell layer**. All other rows give the quantity written in the formula column. Maintaining worlds does not switch anything off, so these are not maintenance costs (14.6), and switch-off costs are not gravitational sources either (3-h). Lengths use ℓ_VP = ℓ_P.

**F.1 Korean Large-Number Units (traditional myriad-based 10⁴-step scale)**

| man (萬) | eok (億) | jo (兆) | gyeong (京) | hae (垓) | ja (秭) | yang (穰) | gu (溝) | gan (澗) | jeong (正) | jae (載) | geuk (極) | hanghasa (恒河沙) | aseunggi (阿僧祇) | nayuta (那由他) | bulgasaui (不可思議) | muryangdaesu (無量大數) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10⁴ | 10⁸ | 10¹² | 10¹⁶ | 10²⁰ | 10²⁴ | 10²⁸ | 10³² | 10³⁶ | 10⁴⁰ | 10⁴⁴ | 10⁴⁸ | 10⁵² | 10⁵⁶ | 10⁶⁰ | 10⁶⁴ | 10⁶⁸ |

**F.2 Switch-off cost of 1 m³ (2.5 × 10⁴⁵ J = 25 jae J)**

| Comparison benchmark | Multiple |
|---|---|
| Solar luminosity duration | ~2.05 × 10¹¹ yr (205 billion years) |
| Age of the universe (13.8 billion years) | ~15× |
| Hiroshima atomic bomb (15 kt) | ~4.0 × 10³¹ bombs (~4,000 yang) |
| Tsar Bomba (50 Mt) | ~1.2 × 10²⁸ bombs (~1.2 yang) |
| Annual human energy consumption (~6 × 10²⁰ J) | ~4 × 10²⁴ yr (~4 ja yr) |
| E = mc² of the entire Earth mass | ~4,620× |
| E = mc² of the entire solar mass | ~1.4% |
| Total energy of a supernova (~10⁴⁶ J) | ~1/4 |

**F.3 One observable universe**: radius approx. 4.4 × 10²⁶ m. Critical density (for Hubble constant 67.4 km/s/Mpc) × volume × c² ≈ 2.7 × 10⁷¹ J ≈ 2,700 muryangdaesu J. Dark energy approx. 68.5%, dark matter approx. 26.6%, ordinary matter approx. 4.9% (Planck satellite 2018). In general relativity, the total energy of the universe is not a rigorously defined quantity, so this value is an estimate.

**F.4 Scales by Domain Size**

| Domain | Radius | Switch-off cost | Required n₁ to open by self-comprehension |
|---|---|---|---|
| Observable-universe size | 4.4 × 10²⁶ m | ~10¹²⁶ J | ~204 bits |
| Earth : grain of sand = domain : universe (for 1 mm sand-grain diameter) | 5.6 × 10³⁶ m | ~10¹⁵⁶ J | ~238 bits |
| Universe : grain of sand = domain : universe (for 1 mm sand-grain diameter) | 3.9 × 10⁵⁶ m | ~6 × 10²¹⁵ J | ~304 bits |
| 10²² (100 hae) copies of the above domain | | ~6 × 10²³⁷ J | ~328 bits |
| A googolplex copies | | ~10^(10¹⁰⁰) J | ~1.1 × 10¹⁰⁰ bits |

Energy grows multiplicatively while bits grow only additively. In 3 dimensions, when comprehension is sufficiently large, every 8-fold increase in contained volume costs 1 bit. For a designator with oracle access to the Prime Designator, the bit column is not a constraint (7-6″); for a designator with self-comprehension alone, this column is a hard wall.

**F.5 Per-Bit Multiplier of Self-Product Spaces vs. a Googolplex**

| Self-product count k | Dimension D_k | Multiplier per bit | Comparison with googolplex (10^(10¹⁰⁰)) |
|---|---|---|---|
| 6 | 7.62 × 10²⁷ | ~10^(2.3 × 10²⁷) | Smaller |
| 7 | 5.81 × 10⁵⁵ | ~10^(1.7 × 10⁵⁵) | Smaller |
| 8 | 3.38 × 10¹¹¹ | ~10^(1.0 × 10¹¹¹) | Larger |

Any space of dimension greater than 3 has infinite volume when measured with a 3D ruler (13.3), so no J/m³-based energy value can be assigned to a self-product space.

**F.6 Values Added in Version 1.8 (Dust Value for Existence Cut Corrected in Version 1.9)** [Reality Calculation]

| Quantity | Formula | Result |
|---|---|---|
| τ_Ω of refined-layer domains | Δρ_H / (π√2) | 5.58 × 10⁴⁴ J/m³ = 2.68 × 10⁷ GeV⁴ |
| Sheet tension | π√2 τ_Ω ℓ_P | 4.007 × 10¹⁰ J/m² = 9.58 tons of TNT |
| Wall mass per area | Bulk wall 𝒯_Ω/(2c²), sheet 𝒯_Ω/c² | Bulk wall 0.223 mg/m², sheet 0.446 mg/m² |
| Football-pitch-sized sheet | 7,140 m² × 𝒯_Ω | 2.86 × 10¹⁴ J = 4.56× Hiroshima (6.28 × 10¹³ J) |
| 1 km² sheet | 10⁶ m² × 𝒯_Ω | 4.01 × 10¹⁶ J = 9.58 megatons of TNT |
| Earth-cross-section sheet | π(6.371 × 10⁶ m)² × 𝒯_Ω | 5.11 × 10²⁴ J |
| Dust from existence cut (steel) | 7,850 kg/m³ × a_cell (3.3, F.7) + sheet mass 0.446 mg/m² | 2.23 mg/m² |
| Sheet pair annihilation | 2𝒯_Ω | 8.01 × 10¹⁰ J/m² |
| Electric field inverting the hilltop | √(2τ_Ω/ε₀) | 1.12 × 10²⁸ V/m = 8.5 × 10⁹× Schwinger critical field |
| μ_R matching τ_Ω | Sum in (6-k) = τ_Ω | 420 GeV |
| μ_R where the sign of τ_Ω flips | Sum in (6-k) = 0 | 180 GeV |
| Nuclear matter / τ_Ω | 2.07 × 10³⁴ / 5.58 × 10⁴⁴ | 3.7 × 10⁻¹¹ |
| Wall of a Higgs VEV step (realistic field theory, real-scalar ±v kink estimate) | (2/3) m_H v² (full tension of a real-scalar ±v kink; 0↔v is half) | 5.06 × 10⁶ GeV³ = 2.08 × 10²⁸ J/m² |
| Thermal circle circumference at 300 K | ħc / (k_B T) | 7.6 μm |
| Growth time t_g | √2 t_P | 7.62 × 10⁻⁴⁴ s |
| Zeno time t_Z | 2 t_P | 1.08 × 10⁻⁴³ s (t_Z² = 1.16 × 10⁻⁸⁶ s²) |
| Reference volume V_1 | 30√2π² cells | 418.7 cells; one growing mode per 167.5 cells (counting with the lattice dispersion (6-j) gives ~1 per 161 cells, and V_1 ≈ 400 to 417 cells) |
| Spacetime cell coefficient | 120√2π² | 1,675 |
| One reference volume for 1 s | (1 s) / t_Z² | 8.60 × 10⁸⁵ Hz |
| One reference volume for 1 yr | (3.156 × 10⁷ s) / t_Z² | 2.71 × 10⁹³ Hz |
| 1 m³ for 1 s | (1 m³ / V_1)(1 s) / t_Z² | 4.87 × 10¹⁸⁷ Hz |
| Lifetime upper bound of a cognizer inside a domain | t_P / ln cosh(1/√2) | 4.32 t_P = 2.33 × 10⁻⁴³ s |
| Refresh interval of a 1 m cognizer | L / c | 3.3 × 10⁻⁹ s = 4.4 × 10³⁴× t_g |
| Computational limit of 1 kg | 2mc² / (πħ) | 5.43 × 10⁵⁰ /s |
| Computational limit of 1 J | 2 / (πħ) | 6.04 × 10³³ /s |
| Computational limit per 1 m radius | c⁴ / (πħG) | 3.65 × 10⁷⁷ /s |
| Energy to hold one reference volume at 1 bit for 1 s | πħ(1 s) / (2 t_Z²) | 1.42 × 10⁵² J = 7.97 × 10⁴× solar rest-mass energy |
| Energy to hold 1 m³ at 1 bit for 1 s | Above value × (1 m³ / V_1) | 8.06 × 10¹⁵³ J |
| Invariant ratio | ln 20 / ln 27 | 0.90894 |
| ③ dimming cost | (1 − σ²)² | 0.99: 0.040%, 0.9: 3.61%, 0.5: 56.3%, 1.1: 4.41%, 2: 900% |
| Strong coupling at the lattice scale | α_s(π/ℓ_P), 1-loop | 0.0186 (1/α_s = 53.75) |
| ④ dimming coefficient C_Ω | 2π / (9 α_s(π/ℓ_P)) | 37.5 (5.92 if applied at the Z-mass scale) |
| From σ_g to dimming ratio | exp[−37.5(1/σ² − 1)] | 0.95: 0.0174, 0.99: 0.467, 1.01: 2.09, 1.05: 32.7 |
| Comprehension required for 10% dimming-ratio precision | log₂(2C_Ω / 0.1) | 9.6, i.e., 10 bits |
| Dimming-ratio gradient producing 1 g | g / (0.99 c²) | 1.10 × 10⁻¹⁶ /m (1.47 × 10⁻¹⁸ /m in σ_g) |
| Equivalent electric field of a 10⁻⁶ /m Higgs gradient | 0.99 × m_e c² × 10⁻⁶ /m ÷ e | 0.51 V/m |
| 300 K blackbody radiation | σ_SB T⁴ | 459 W/m²; 5.77 kW for a sphere of radius 1 m |
| Radiative loss ratio of human skin | 306 K: 497 W/m²; 418 W/m² received back from 293 K walls | 497 / (497 − 418) = 6.3× |
| Air inflow | ¼ρv̄ ~ 0.579ρc_s | 139–239 kg/m²/s (293 K, 1 atm) |
| 2¹²⁷ − 1 | | 170141183460469231731687303715884105727 |
| That number × ℓ_P | | 2,749.9 m |
| (2⁵²¹ − 1) × ℓ_P | | 1.11 × 10¹²² m |
| Surface area of a k-stage sponge (side length 1) | 2(20/9)^k + 4(8/9)^k | k = 0..3: 6, 8, 13.04, 24.76 |
| Bracket factor in sponge wall energy | 2(20/27)^k + 4(8/27)^k | k = 10: 0.0995, 50: 6.1 × 10⁻⁷, 73: 6.1 × 10⁻¹⁰, 100: 1.9 × 10⁻¹³ |

**F.7 Values Added in Version 1.9** [Reality Calculation]

| Quantity | Formula | Result |
|---|---|---|
| One layer of atomic cells in iron (steel) | a_cell = n_N^(−1/3), n_N = 7,850 kg/m³ ÷ 55.845 u = 8.47 × 10²⁸ /m³ | 0.228 nm, 1.93 × 10¹⁹ per m², 1.79 mg/m² |
| Gluon cut (1 m² of steel) | 0.99 × 7,850 kg/m³ × a_cell × c² | 1.59 × 10¹¹ J = 38.0 tons of TNT |
| Under nucleus-level incorporation (comparison) | n_N × 2r_nuc × m_Fe × 0.99c², r_nuc = 1.2 fm × 56^(1/3) | 6.4 × 10⁶ J |
| Upper bound for a bulk wall not to form a black hole (R = 1 km, cell ℓ_P) | 𝒯_Ω/2 < c⁴/(8πG R) | 𝒯_Ω/2 < 4.82 × 10³⁹ J/m², τ_Ω < 1.34 × 10⁷⁴ J/m³ |
| Safe radius of a baseline bulk wall | c⁴ / (8πG 𝒯_Ω/2) | 2.40 × 10³² m ≈ 5.5 × 10⁵× observable-universe radius |
| Planck-density bulk wall | (π/√2) ρ_P ℓ_P, ρ_P = c⁷/(ħG²) = 4.63 × 10¹¹³ J/m³ | 1.66 × 10⁷⁹ J/m² = 1.85 × 10⁶² kg/m², safe radius 2.89 × 10⁻³⁷ m |
| Baseline value / Δρ_H | 1/(π√2) | 0.225 |

## Appendix G. Machine-Verified Theorems [Reality: Lean-Verified]

These theorems were formalized in the proof assistant Lean and **checked and passed line by line by computer**. The verification environment is live.lean-lang.org (Lean v4.35.0, latest Mathlib), and the verification date is 2026-10-20. Among the theorems verified across six rounds, the 68 currently used in VP (including 2 instances) are included here. Seven theorems belonging to sections removed from VP in Version 1.7 (3 for lattice duplication counting, 4 for hierarchical nested information) have been omitted. None of the included theorems relies on `sorryAx` (the omitted-proof marker). The final passing version of each round has no errors, and the remaining warnings are only deprecation notices for names scheduled for removal (Round 5 and 6 notes).

What Appendix G verifies are the **mathematical propositions** on which VP relies. VP's physical axioms, and the choices mapping the framework to mathematics (primitive-layer domain = Menger sponge, refinement = Markov kernel, lattice = 4D spacetime lattice, etc.), are not subjects of verification.

| Round | Theorem | Document Location | Axioms Used (where printed) | Status |
|---|---|---|---|---|
| 1 | Dimension-squaring rule: D_k = D₀^(2^k) | 13.2 | propext | Pass |
| 1 | Cubic-law error bound: if 0 ≤ x ≤ 1, then (1 − x)^D ≥ 1 − D·x | 7-3 | Standard three | Pass |
| 1 | Range of the Menger sponge dimension: 2 < ln 20 / ln 3 < 3 | 13.1, 13.3 | Standard three | Pass |
| 1 | Bit efficiency of the pre-self-product fractal: 2^(ln 20 / ln 3) < 8 | 13.1 Table | Standard three | Pass |
| 2 | Remaining mass = 0 ⟺ σ_H = σ_g = 0 | Ch. 12 Table A | **None** | Pass |
| 2 | Turning off only the Higgs leaves 99% of the mass | Ch. 12 Table A | Not printed | Pass |
| 2 | k = 6 self-product dimension: 7.62336 × 10²⁷ < 2.726833^64 < 7.62337 × 10²⁷ | 13.2 | Standard three | Pass |
| 2 | The halting problem is undecidable | 7-7 | Standard three | Pass |
| 3 | Refinement (measurable map) cannot increase distinguishability | Theorem 9 | Not printed | Pass |
| 3 | No further processing after refinement can exceed the primitive layer | Theorem 9 | Not printed | Pass |
| 4 | Noisy refinement (Markov kernel) also cannot increase distinguishability | Theorem 9, 7-9 | Not printed | Pass |
| 4 | Stacking two stages of noisy refinement still cannot exceed the primitive layer | Theorem 9 | Standard three | Pass |
| 4 | Indistinguishability at the primitive layer (D_KL = 0) implies indistinguishability after refinement | Theorem 9 | Standard three | Pass |
| 5 | Count of kept cells: 20 cells in {0, 1, 2}³ have at most one middle coordinate | 13.1 | Standard three | Pass |
| 5 | (1/3)^(ln 20 / ln 3) = 1/20, i.e., 20 · (1/3)^s = 1 | 13.1 | Not printed | Pass |
| 5 | Dimension ≤ ln 20 / ln 3 for any bounded set covered by 20 maps of ratio 1/3 (arbitrary metric space) | 13.1 | Standard three | Pass |
| 5 | The Menger sponge is covered by 20 scaled copies of itself | 13.1 | Not printed | Pass |
| 5 | The Menger sponge is nonempty and bounded | 13.1 | Not printed | Pass |
| 5 | **Hausdorff dimension of the Menger sponge ≤ ln 20 / ln 3** | 13.1 | Standard three | Pass |
| 5 | Same when transferred to the Euclidean metric | 13.1 | Standard three | Pass |
| 5 | **3D volume of the Menger sponge = 0** | 13.3 | Standard three | Pass |
| 5 | 18 auxiliary lemmas (contraction ratio of word composition, cover induction, cover sum, Lipschitz property, injectivity, and cube preservation of the maps, decreasing stages, cell-list check, dimension < 3, etc.) | 13.1, 13.3 | Not printed | Pass |
| 6 | Coding map: every infinite word ω maps to the point Σ c(ωₙ) / 3ⁿ⁺¹ in the sponge | 13.1 | Standard three | Pass |
| 6 | Under the uniform product measure on word space, the mass of a cylinder with the first n letters fixed = 20⁻ⁿ | 13.1 | Standard three | Pass |
| 6 | Under the pushforward measure on the sponge, the mass of the sponge ≥ 1 | 13.1 | Standard three | Pass |
| 6 | Lattice counting: the measure of words landing in a set of diameter ≤ 3⁻ⁿ is ≤ 125 · 20⁻ⁿ | 13.1 | Standard three | Pass |
| 6 | Mass upper bound: for any set t of diameter ≤ 1/3, μ(t) ≤ 2500 · diam(t)^s | 13.1 | Not printed | Pass |
| 6 | **Hausdorff dimension of the Menger sponge ≥ ln 20 / ln 3** | 13.1 | Not printed | Pass |
| 6 | **Hausdorff dimension of the Menger sponge = ln 20 / ln 3** | 13.1 | Standard three | Pass |
| 6 | Equality also holds in the Euclidean metric | 13.1 | Standard three | Pass |
| 6 | **2D area of the Menger sponge = ∞** | 13.3 | Standard three | Pass |
| 6 | 19 auxiliary lemmas and instances (series convergence and bounds, first-letter separation, uniform measure, measurability, injectivity of lattice indices, cell boundaries, 20⁻¹ = (1/3)^s, ln 20 / ln 3 > 2, etc.) | 13.1, 13.3 | Not printed | Pass |

- "Standard three" refers to propext, Classical.choice, and Quot.sound, the standard axioms used across all of Lean mathematics. Working with real numbers (ℝ) or measures typically invokes all three together.
- **No axioms** is the strongest grade. Because the computer exhaustively counts and verifies all finite cases (`decide`), it borrows no axioms at all.
- "Not printed" marks theorems for which `#print axioms` was not separately printed. Since the same file passed without errors, the proofs are complete.
- The dimension-squaring rule was verified over the natural numbers. As a check, `#eval dimSeq 2 3` was also confirmed to output 2^(2³) = 256.
- Substituting x = 2^(−n) into the cubic-law error bound gives the statement in 7-3 that "the approximation error per parenthesized factor is at most about D·2^(−n)".
- The Menger sponge theorem translates 3² < 20 < 3³ into logarithms. It guarantees the premise in 13.3 (3D volume 0, infinite area) that the space prior to the first self-product (k = 0) is larger than a surface and smaller than a solid.
- The bit-efficiency theorem follows as a corollary, guaranteeing the statement in the 7-3 table that a pre-self-product fractal domain had a lower cell-count multiplier per bit of comprehension than a 3D domain (8).
- **What Lean caught**: The hypothesis 0 ≤ x was not used in this proof (unused-variable warning). Because Bernoulli's inequality holds whenever x ≤ 2, this theorem holds under a wider condition than stated in the text. In VP, x = 2^(−n) > 0, so the result is unaffected.

**Round 2 Notes**
- Mass model: The "about 1%, about 99%" of Chapter 12 Table A was translated into an integer model with Higgs share 1 and strong-interaction (QCD) share 99. Since σ_off does not participate in mass, it is omitted from the arguments. The result in Table A that all constituent particles disperse at the speed of light only when both ③ and ④ are turned off is `all_lightspeed_iff`.
- k = 6 numerical value: Taking the reference value 2.726833 as a rational number and raising it to the power 2^6 = 64 confirms that the 7.6233636 × 10²⁷ of 13.2 lies between 7.62336 × 10²⁷ and 7.62337 × 10²⁷.
- Halting problem: Uses Mathlib's `ComputablePred.halting_problem` directly. It guarantees the premise behind the statement in 7-7 that computation requires an oracle.

**Round 3 and 4 Notes**
- The information-theoretic version of Theorem 9 is a theorem obtained after adopting the correspondence "refinement = measurable map or Markov kernel, distinguishability = KL divergence". This correspondence is a modeling choice of VP [VP Interpretation], and what Lean guarantees is the inequality that follows. The data-processing inequality at the core of the proof is cited from Mathlib (`InformationTheory.klDiv_map_le`, `klDiv_comp_right_le`).
- The Markov-kernel version contains the measurable-map version as a special case. This means that even an actual refinement incorporating the cancellation error η_s of 7-9 cannot exceed the primitive layer.


**Round 5 Notes**
- Definition of the Menger sponge: Starting from the unit cube [0, 1]³, it is the intersection of the stages obtained by applying the 20 Menger maps (x ↦ (x + cell position) / 3) k times. This is the exact definition in 13.1. The cell list was checked with `decide` (coordinates 0..2, at most one middle coordinate, all 20 cells distinct). Combined with `menger_cells`, which proves there are exactly 20 such cells, this guarantees that the list contains all kept cells.
- Upper-bound argument: Covering by the 20^k scaled copies of length-k words makes the sum of s-th powers of diameters 20^k · (3^(−k) · diam)^s = diam^s, finite and independent of k. Hence the s-dimensional Hausdorff measure is finite and the dimension is ≤ s (Mathlib `hausdorffMeasure_le_liminf_sum`, `dimH_le_of_hausdorffMeasure_ne_top`).
- The key lemma "the sponge is covered by 20 scaled copies of itself" uses proof by contradiction. If a point lies in none of the 20 scaled copies, then for each copy there is a stage at which the point is missing, and a contradiction arises at the stage following the deepest of those stages. This was derived directly from the intersection definition without attractor theory (the Hutchinson operator).
- The coordinate space was set up as `Fin 3 → ℝ` with the supremum-coordinate metric. Since linear homeomorphisms preserve Hausdorff dimension (`ContinuousLinearEquiv.dimH_image`), the same holds in the Euclidean metric.
- Zero volume: Since dimension < 3, the 3D Hausdorff measure is 0 (`hausdorffMeasure_of_dimH_lt`), and on `Fin 3 → ℝ` that measure equals Lebesgue measure (volume) (`hausdorffMeasure_pi_real`). This guarantees the "3D volume 0" of 13.3.
- Scope: Round 5 goes up to the upper bound. The lower bound was verified in Round 6.
- At the time of verification, the Round 5 file emitted 1 deprecation warning for `push_neg`. It is an advisory to switch to the new syntax `push Not` and is unrelated to the validity of the proof.

**Round 6 Notes**
- Lower-bound route: Instead of the open set condition of the general Moran theorem, the **triadic lattice structure** of the Menger sponge was used. The coding map (infinite word ω ↦ Σ c(ωₙ) / 3ⁿ⁺¹) is defined as an explicit series, and the uniform product measure on word space (Mathlib `Measure.infinitePi`) is constructed and pushed forward onto the sponge.
- Core counting: Points landing in a set of diameter ≤ 3⁻ⁿ have lattice cell indices within ±2 of a reference value in each coordinate, spanning at most 5³ = 125 cells. Since equal cell indices imply equal first n letters (triadic digit separation, `omega`), the mass of a single cell is at most 20⁻ⁿ.
- From this follows μ(t) ≤ 2500 · diam(t)^s for every set t of diameter ≤ 1/3 (the constant 2500 = 125 × 20 does not affect the result), and the mass distribution principle (`Measure.le_hausdorffMeasure`) gives s-dimensional Hausdorff measure ≥ 1/2500 > 0, hence dimension ≥ s. Combined with the Round 5 upper bound, this yields equality.
- Infinite area: Since ln 20 / ln 3 > 2, the 2D Hausdorff measure is infinite (`hausdorffMeasure_of_lt_dimH`). This guarantees the "area ∞" of 13.3.
- Relation to the general Moran theorem: The general form in the lean-eval benchmark was solved privately in 6 AI submissions. The Round 6 proof is an independent route restricted to the Menger sponge, and the full code appears below.
- Mathlib naming changes observed during the work: `measurable_pi_lambda` → `Measurable.of_eval`, making the argument of `zero_le` implicit, and removal of `mul_le_mul_left'` (replaced by `gcongr`). The warnings in the passing file are deprecation notices for `push_neg` and `Set.mem_setOf_eq` and one unused simp argument `Fin.val_mk`.

**Round 1 Code**

```lean
import Mathlib

-- ===== VP 13.2: 차원 제곱 규칙 =====
def dimSeq (d0 : Nat) : Nat → Nat
  | 0 => d0
  | k + 1 => dimSeq d0 k * dimSeq d0 k

theorem dim_square_rule (d0 k : Nat) : dimSeq d0 k = d0 ^ (2 ^ k) := by
  induction k with
  | zero => simp [dimSeq]
  | succ k ih =>
    simp only [dimSeq, ih]
    rw [← Nat.pow_add, Nat.pow_succ, Nat.mul_two]

-- ===== VP 7-3: 입방 법칙의 오차 =====
theorem cubic_law_error (x : ℝ) (D : ℕ) (hx : 0 ≤ x) (hx1 : x ≤ 1) :
    1 - D * x ≤ (1 - x) ^ D := by
  have h := one_add_mul_le_pow (a := -x) (by linarith) D
  simpa [sub_eq_add_neg, mul_neg] using h

-- ===== VP 13.1 / 13.3: 맹거 스펀지 차원은 2와 3 사이 =====
theorem menger_dim_bounds :
    2 < Real.log 20 / Real.log 3 ∧ Real.log 20 / Real.log 3 < 3 := by
  have h3 : 0 < Real.log 3 := Real.log_pos (by norm_num)
  constructor
  · rw [lt_div_iff₀ h3]
    have h1 : Real.log 9 < Real.log 20 := Real.log_lt_log (by norm_num) (by norm_num)
    have h9 : Real.log 9 = 2 * Real.log 3 := by
      rw [show (9 : ℝ) = 3 ^ 2 by norm_num, Real.log_pow]; norm_num
    linarith
  · rw [div_lt_iff₀ h3]
    have h1 : Real.log 20 < Real.log 27 := Real.log_lt_log (by norm_num) (by norm_num)
    have h27 : Real.log 27 = 3 * Real.log 3 := by
      rw [show (27 : ℝ) = 3 ^ 3 by norm_num, Real.log_pow]; norm_num
    linarith

-- ===== VP 13.1 표: 자기 곱 이전 프랙탈의 1비트당 배율 2^D₀ < 8 (3차원) =====
theorem fractal_first_efficiency :
    (2 : ℝ) ^ (Real.log 20 / Real.log 3) < 8 := by
  have h := Real.rpow_lt_rpow_of_exponent_lt (by norm_num : (1 : ℝ) < 2) menger_dim_bounds.2
  have h8 : (2 : ℝ) ^ (3 : ℝ) = 8 := by
    rw [show (3 : ℝ) = ((3 : ℕ) : ℝ) by norm_num, Real.rpow_natCast]; norm_num
  linarith

#print axioms dim_square_rule   -- [propext]
#print axioms cubic_law_error   -- [propext, Classical.choice, Quot.sound]
#print axioms menger_dim_bounds              -- [propext, Classical.choice, Quot.sound]
#print axioms fractal_first_efficiency   -- [propext, Classical.choice, Quot.sound]
```

**Round 2 Code**

```lean
import Mathlib

-- ===== VP 12장 표 A: 남는 질량(%) =====
def massLeft (higgsOn gluonOn : Bool) : Nat :=
  (if higgsOn then 1 else 0) + (if gluonOn then 99 else 0)

theorem all_lightspeed_iff (h g : Bool) :
    massLeft h g = 0 ↔ (h = false ∧ g = false) := by
  cases h <;> cases g <;> decide

theorem higgs_off_only : massLeft false true = 99 := by decide

-- ===== VP 13.2: k = 6 자기 곱 차원 =====
theorem self_product_k6 :
    (7.62336e27 : ℚ) < (2726833 / 1000000 : ℚ) ^ 64 ∧
    (2726833 / 1000000 : ℚ) ^ 64 < 7.62337e27 := by
  norm_num

-- ===== VP 7-7: 정지 문제는 결정 불가능 =====
open Nat.Partrec in
theorem vp_halting_root : ¬ ComputablePred (fun c : Code => (c.eval 0).Dom) :=
  ComputablePred.halting_problem 0

#print axioms all_lightspeed_iff   -- does not depend on any axioms
#print axioms self_product_k6            -- [propext, Classical.choice, Quot.sound]
#print axioms vp_halting_root      -- [propext, Classical.choice, Quot.sound]
```

**Round 3 Code**

```lean
import Mathlib

open MeasureTheory InformationTheory

-- ===== VP 정리 9: 층위 단방향성 (정보판) =====
-- 원시 층의 두 상태 μ, ν를 정제(가측 사상 g)하면 구별 가능성(KL)은 늘지 않는다
theorem refine_no_gain {X Y : Type*} [MeasurableSpace X] [MeasurableSpace Y]
    (μ ν : Measure X) [IsFiniteMeasure μ] [IsFiniteMeasure ν]
    {g : X → Y} (hg : Measurable g) :
    klDiv (μ.map g) (ν.map g) ≤ klDiv μ ν :=
  klDiv_map_le μ ν hg

-- 정제 층에서 무엇을 더 해도(f) 원시 층을 넘지 못한다
theorem no_climb_back {X Y Z : Type*} [MeasurableSpace X] [MeasurableSpace Y]
    [MeasurableSpace Z] (μ ν : Measure X) [IsFiniteMeasure μ] [IsFiniteMeasure ν]
    {g : X → Y} {f : Y → Z} (hg : Measurable g) (hf : Measurable f) :
    klDiv ((μ.map g).map f) ((ν.map g).map f) ≤ klDiv μ ν :=
  (klDiv_map_le (μ.map g) (ν.map g) hf).trans (klDiv_map_le μ ν hg)

#print axioms no_climb_back
```

**Round 4 Code**

```lean
import Mathlib

open MeasureTheory ProbabilityTheory InformationTheory

-- ===== VP 정리 9 강화: 잡음 섞인 정제(마르코프 커널 κ) =====
theorem noisy_refine_no_gain {X Y : Type*} [MeasurableSpace X] [MeasurableSpace Y]
    (μ ν : Measure X) [IsFiniteMeasure μ] [IsFiniteMeasure ν]
    (κ : Kernel X Y) [IsMarkovKernel κ] :
    klDiv (κ ∘ₘ μ) (κ ∘ₘ ν) ≤ klDiv μ ν :=
  klDiv_comp_right_le μ ν κ

-- 잡음 정제를 두 단 쌓아도(κ 다음 η) 원시 층을 넘지 못한다
theorem noisy_chain {X Y Z : Type*} [MeasurableSpace X] [MeasurableSpace Y]
    [MeasurableSpace Z] (μ ν : Measure X) [IsFiniteMeasure μ] [IsFiniteMeasure ν]
    (κ : Kernel X Y) [IsMarkovKernel κ] (η : Kernel Y Z) [IsMarkovKernel η] :
    klDiv (η ∘ₘ (κ ∘ₘ μ)) (η ∘ₘ (κ ∘ₘ ν)) ≤ klDiv μ ν :=
  (klDiv_comp_right_le (κ ∘ₘ μ) (κ ∘ₘ ν) η).trans (klDiv_comp_right_le μ ν κ)

-- 원시 층에서 구별되지 않는 두 상태는 어떤 정제로도 구별해낼 수 없다
theorem no_info_from_nothing {X Y : Type*} [MeasurableSpace X] [MeasurableSpace Y]
    (μ ν : Measure X) [IsFiniteMeasure μ] [IsFiniteMeasure ν]
    (κ : Kernel X Y) [IsMarkovKernel κ] (h : klDiv μ ν = 0) :
    klDiv (κ ∘ₘ μ) (κ ∘ₘ ν) = 0 :=
  nonpos_iff_eq_zero.mp ((klDiv_comp_right_le μ ν κ).trans h.le)

#print axioms noisy_chain            -- [propext, Classical.choice, Quot.sound]
#print axioms no_info_from_nothing   -- [propext, Classical.choice, Quot.sound]
```

**Round 5 Code** (two blocks; the second block is an entire file)

```lean
import Mathlib

-- 맹거 스펀지에서 남길 칸: 좌표 중 1(가운데)이 많아야 하나
def keepCell (c : Fin 3 × Fin 3 × Fin 3) : Bool :=
  ((if c.1 = 1 then 1 else 0) + (if c.2.1 = 1 then 1 else 0)
    + (if c.2.2 = 1 then 1 else 0) : Nat) ≤ 1

theorem menger_cells :
    (Finset.univ.filter (fun c => keepCell c = true)).card = 20 := by
  decide

#print axioms menger_cells   -- [propext, Classical.choice, Quot.sound]
```

```lean
import Mathlib

open MeasureTheory Metric Filter Topology
open scoped ENNReal NNReal

namespace VPMenger

-- [S] 닮음 차원 s = ln 20 / ln 3
noncomputable def mengerDim : ℝ := Real.log 20 / Real.log 3

theorem mengerDim_nonneg : 0 ≤ mengerDim :=
  div_nonneg (Real.log_nonneg (by norm_num)) (Real.log_nonneg (by norm_num))

-- [S1] (1/3)^s = 1/20, 즉 20 · (1/3)^s = 1
theorem third_rpow_mengerDim : ((3 : ℝ≥0)⁻¹) ^ mengerDim = (20 : ℝ≥0)⁻¹ := by
  apply NNReal.eq
  rw [NNReal.coe_rpow]
  push_cast
  have h3 : Real.log 3 ≠ 0 := (Real.log_pos (by norm_num)).ne'
  rw [Real.rpow_def_of_pos (by norm_num : (0 : ℝ) < 3⁻¹), Real.log_inv, mengerDim,
    show -Real.log 3 * (Real.log 20 / Real.log 3) = -Real.log 20 by field_simp,
    Real.exp_neg, Real.exp_log (by norm_num : (0 : ℝ) < 20)]

-- [A3] 길이 k 단어 w의 합성 사상 f_{w0} ∘ f_{w1} ∘ ⋯
def wordMap {X : Type*} {n : ℕ} (f : Fin n → X → X) : (k : ℕ) → (Fin k → Fin n) → X → X
  | 0, _ => id
  | k + 1, w => f (w 0) ∘ wordMap f k (Fin.tail w)

-- [A3] 각 사상이 비율 c면 길이 k 합성은 비율 c^k
theorem wordMap_lipschitz {X : Type*} [PseudoEMetricSpace X] {n : ℕ} (f : Fin n → X → X)
    {c : ℝ≥0} (hf : ∀ i, LipschitzWith c (f i)) :
    ∀ (k : ℕ) (w : Fin k → Fin n), LipschitzWith (c ^ k) (wordMap f k w)
  | 0, _ => by
      rw [pow_zero]
      exact LipschitzWith.id
  | k + 1, w => by
      have h := (hf (w 0)).comp (wordMap_lipschitz f hf k (Fin.tail w))
      rw [show c ^ (k + 1) = c * c ^ k by ring]
      exact h

-- [A4] S ⊆ ⋃ fᵢ(S) 이면 모든 k에서 S ⊆ ⋃_{|w| = k} f_w(S)
theorem subset_iUnion_wordMap {X : Type*} {n : ℕ} (f : Fin n → X → X) {S : Set X}
    (hS : S ⊆ ⋃ i, f i '' S) :
    ∀ k : ℕ, S ⊆ ⋃ w : Fin k → Fin n, wordMap f k w '' S
  | 0 => by
      intro x hx
      exact Set.mem_iUnion.2 ⟨Fin.elim0, x, hx, rfl⟩
  | k + 1 => by
      intro x hx
      obtain ⟨i, hi⟩ := Set.mem_iUnion.1 (hS hx)
      obtain ⟨y, hy, rfl⟩ := hi
      obtain ⟨w, hw⟩ := Set.mem_iUnion.1 (subset_iUnion_wordMap f hS k hy)
      obtain ⟨z, hz, rfl⟩ := hw
      refine Set.mem_iUnion.2 ⟨Fin.cons i w, z, hz, ?_⟩
      simp [wordMap, Fin.tail_cons, Fin.cons_zero]

-- [B2] 단계 k 덮개의 합은 diam(S)^s 이하 (k와 무관)
theorem cover_sum_le {X : Type*} [PseudoEMetricSpace X] (f : Fin 20 → X → X)
    (hf : ∀ i, LipschitzWith (3⁻¹) (f i)) (S : Set X) (k : ℕ) :
    ∑ w : Fin k → Fin 20, ediam (wordMap f k w '' S) ^ mengerDim ≤ ediam S ^ mengerDim := by
  have hs := mengerDim_nonneg
  have key : ((20 : ℝ≥0) ^ k * ((3⁻¹ : ℝ≥0) ^ k) ^ mengerDim : ℝ≥0) = 1 := by
    rw [← NNReal.rpow_natCast_mul, mul_comm (k : ℝ) mengerDim, NNReal.rpow_mul_natCast,
      third_rpow_mengerDim, ← mul_pow, mul_inv_cancel₀ (by norm_num : (20 : ℝ≥0) ≠ 0), one_pow]
  have key' : ((20 ^ k : ℕ) : ℝ≥0∞) * ((((3⁻¹ : ℝ≥0) ^ k) ^ mengerDim : ℝ≥0) : ℝ≥0∞) = 1 := by
    have h20 : ((20 ^ k : ℕ) : ℝ≥0∞) = (((20 : ℝ≥0) ^ k : ℝ≥0) : ℝ≥0∞) := by simp
    rw [h20, ← ENNReal.coe_mul, key, ENNReal.coe_one]
  calc ∑ w : Fin k → Fin 20, ediam (wordMap f k w '' S) ^ mengerDim
      ≤ ∑ _w : Fin k → Fin 20, ((((3⁻¹ : ℝ≥0) ^ k : ℝ≥0) : ℝ≥0∞) * ediam S) ^ mengerDim :=
        Finset.sum_le_sum fun w _ =>
          ENNReal.rpow_le_rpow ((wordMap_lipschitz f hf k w).ediam_image_le S) hs
    _ = ediam S ^ mengerDim := by
        simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fun, Fintype.card_fin,
          nsmul_eq_mul]
        rw [ENNReal.mul_rpow_of_nonneg _ _ hs, ← ENNReal.coe_rpow_of_nonneg _ hs, ← mul_assoc,
          key', one_mul]

-- [B3·B4] 상한: 비율 1/3 사상 20개에 대해 S ⊆ ⋃ fᵢ(S) 이고 S가 유계면 dimH S ≤ ln 20 / ln 3
theorem dimH_le_mengerDim {X : Type*} [EMetricSpace X] (f : Fin 20 → X → X)
    (hf : ∀ i, LipschitzWith (3⁻¹) (f i)) {S : Set X}
    (hS : S ⊆ ⋃ i, f i '' S) (hD : ediam S ≠ ∞) :
    dimH S ≤ ENNReal.ofReal mengerDim := by
  borelize X
  have hs := mengerDim_nonneg
  have hr : Tendsto (fun k : ℕ => (((3⁻¹ : ℝ≥0) ^ k : ℝ≥0) : ℝ≥0∞) * ediam S) atTop (𝓝 0) := by
    have h1 : Tendsto (fun k : ℕ => (((3⁻¹ : ℝ≥0) ^ k : ℝ≥0) : ℝ≥0∞)) atTop (𝓝 0) := by
      have h0 := NNReal.tendsto_pow_atTop_nhds_zero_of_lt_one (r := (3⁻¹ : ℝ≥0)) (by norm_num)
      simpa using ENNReal.tendsto_coe.2 h0
    simpa using ENNReal.Tendsto.mul_const h1 (Or.inr hD)
  have hμ : μH[mengerDim] S < ∞ := by
    calc μH[mengerDim] S
        ≤ liminf (fun k : ℕ => ∑ w : Fin k → Fin 20, ediam (wordMap f k w '' S) ^ mengerDim)
            atTop :=
          Measure.hausdorffMeasure_le_liminf_sum mengerDim S _ hr
            (fun k w => wordMap f k w '' S)
            (Eventually.of_forall fun k w => (wordMap_lipschitz f hf k w).ediam_image_le S)
            (Eventually.of_forall (subset_iUnion_wordMap f hS))
      _ ≤ liminf (fun _ : ℕ => ediam S ^ mengerDim) atTop :=
          liminf_le_liminf (Eventually.of_forall fun k => cover_sum_le f hf S k)
      _ = ediam S ^ mengerDim := liminf_const _
      _ < ∞ := ENNReal.rpow_lt_top_of_nonneg hs hD
  have h := dimH_le_of_hausdorffMeasure_ne_top (s := S) (d := Real.toNNReal mengerDim)
    (by rw [Real.coe_toNNReal _ hs]; exact hμ.ne)
  exact h

-- [E] 맹거 사상 x ↦ x/3 + tᵢ 는 비율 1/3
theorem mengerMap_lipschitz (t : Fin 20 → EuclideanSpace ℝ (Fin 3)) (i : Fin 20) :
    LipschitzWith (3⁻¹) (fun x : EuclideanSpace ℝ (Fin 3) => (3⁻¹ : ℝ) • x + t i) := by
  refine LipschitzWith.of_dist_le_mul fun x y => ?_
  rw [dist_add_right, dist_smul₀]
  simp

-- [E] 맹거 사상 20개로 자기 자신을 덮는 유계 집합의 차원은 ln 20 / ln 3 이하
theorem menger_dimH_le (t : Fin 20 → EuclideanSpace ℝ (Fin 3))
    {S : Set (EuclideanSpace ℝ (Fin 3))}
    (hS : S ⊆ ⋃ i, (fun x => (3⁻¹ : ℝ) • x + t i) '' S) (hD : ediam S ≠ ∞) :
    dimH S ≤ ENNReal.ofReal mengerDim :=
  dimH_le_mengerDim (fun i x => (3⁻¹ : ℝ) • x + t i) (mengerMap_lipschitz t) hS hD


-- 남길 칸 20개: {0, 1, 2}³ 중 "1"(가운데)이 많아야 하나
def cellsN : Fin 20 → Fin 3 → ℕ :=
  ![![0, 0, 0], ![0, 0, 2], ![0, 2, 0], ![0, 2, 2],
    ![2, 0, 0], ![2, 0, 2], ![2, 2, 0], ![2, 2, 2],
    ![1, 0, 0], ![1, 0, 2], ![1, 2, 0], ![1, 2, 2],
    ![0, 1, 0], ![0, 1, 2], ![2, 1, 0], ![2, 1, 2],
    ![0, 0, 1], ![0, 2, 1], ![2, 0, 1], ![2, 2, 1]]

-- 목록 검사: 좌표는 0~2, 칸마다 "1"은 많아야 하나, 20칸 모두 서로 다름
theorem cellsN_le : ∀ i j, cellsN i j ≤ 2 := by decide
theorem cellsN_one_le : ∀ i, (Finset.univ.filter fun j => cellsN i j = 1).card ≤ 1 := by decide
theorem cellsN_injective : Function.Injective cellsN := by decide
theorem cellsN_zero : cellsN 0 = 0 := by
  funext j
  fin_cases j <;> rfl

-- 맹거 사상: x ↦ (x + 칸 위치) / 3
noncomputable def mengerF (i : Fin 20) (x : Fin 3 → ℝ) : Fin 3 → ℝ :=
  (3⁻¹ : ℝ) • x + (3⁻¹ : ℝ) • (fun j => (cellsN i j : ℝ))

theorem mengerF_lipschitz (i : Fin 20) : LipschitzWith (3⁻¹) (mengerF i) := by
  refine LipschitzWith.of_dist_le_mul fun x y => ?_
  unfold mengerF
  rw [dist_add_right, dist_smul₀]
  simp

theorem mengerF_injective (i : Fin 20) : Function.Injective (mengerF i) := by
  intro x y h
  funext j
  have := congrFun h j
  simp only [mengerF, Pi.add_apply, Pi.smul_apply, smul_eq_mul] at this
  linarith

-- 단위 정육면체를 단위 정육면체 안으로 보냄
theorem mengerF_mapsTo (i : Fin 20) : mengerF i '' Set.Icc 0 1 ⊆ Set.Icc 0 1 := by
  rintro _ ⟨x, ⟨hx0, hx1⟩, rfl⟩
  rw [Pi.le_def] at hx0 hx1
  refine ⟨Pi.le_def.2 fun j => ?_, Pi.le_def.2 fun j => ?_⟩
  · have h0 := hx0 j
    have hc : (0 : ℝ) ≤ cellsN i j := Nat.cast_nonneg _
    simp only [mengerF, Pi.add_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply] at h0 ⊢
    linarith
  · have h1 := hx1 j
    have hc : (cellsN i j : ℝ) ≤ 2 := by exact_mod_cast cellsN_le i j
    simp only [mengerF, Pi.add_apply, Pi.smul_apply, smul_eq_mul, Pi.one_apply] at h1 ⊢
    linarith

-- 단계 k: 정육면체에서 시작해 맹거 사상을 k번 적용
noncomputable def mengerLevel : ℕ → Set (Fin 3 → ℝ)
  | 0 => Set.Icc 0 1
  | k + 1 => ⋃ i, mengerF i '' mengerLevel k

-- 맹거 스펀지 = 모든 단계의 교집합
noncomputable def mengerSponge : Set (Fin 3 → ℝ) := ⋂ k, mengerLevel k

theorem mengerLevel_succ_subset : ∀ k, mengerLevel (k + 1) ⊆ mengerLevel k
  | 0 => by
      show (⋃ i, mengerF i '' Set.Icc 0 1) ⊆ Set.Icc 0 1
      exact Set.iUnion_subset fun i => mengerF_mapsTo i
  | k + 1 => by
      show (⋃ i, mengerF i '' mengerLevel (k + 1)) ⊆ ⋃ i, mengerF i '' mengerLevel k
      exact Set.iUnion_mono fun i => Set.image_mono (mengerLevel_succ_subset k)

theorem mengerLevel_antitone : Antitone mengerLevel :=
  antitone_nat_of_succ_le mengerLevel_succ_subset

-- 핵심: 스펀지는 자기 축소판 20개로 덮인다
theorem mengerSponge_subset : mengerSponge ⊆ ⋃ i, mengerF i '' mengerSponge := by
  intro x hx
  by_contra hnot
  simp only [Set.mem_iUnion, not_exists] at hnot
  -- 각 i마다 x가 빠지는 단계 K i가 있다
  have hK : ∀ i, ∃ k, x ∉ mengerF i '' mengerLevel k := by
    intro i
    by_contra h
    push_neg at h
    apply hnot i
    have hinj : Set.InjOn (mengerF i) (⋃ k, mengerLevel k) :=
      fun _ _ _ _ hab => mengerF_injective i hab
    rw [mengerSponge, Set.InjOn.image_iInter_eq hinj]
    exact Set.mem_iInter.2 h
  choose K hK using hK
  -- 가장 깊은 단계 N 다음 단계에서 모순
  let N := Finset.univ.sup K
  have hx' : x ∈ ⋃ i, mengerF i '' mengerLevel N := Set.mem_iInter.1 hx (N + 1)
  obtain ⟨i, hi⟩ := Set.mem_iUnion.1 hx'
  exact hK i (Set.image_mono (mengerLevel_antitone (Finset.le_sup (Finset.mem_univ i))) hi)

-- 공집합이 아님 (원점이 들어 있음)
theorem zero_mem_mengerLevel : ∀ k, (0 : Fin 3 → ℝ) ∈ mengerLevel k
  | 0 => by
      show (0 : Fin 3 → ℝ) ∈ Set.Icc 0 1
      exact ⟨le_rfl, zero_le_one⟩
  | k + 1 => by
      have h0 : mengerF 0 0 = 0 := by
        funext j
        simp [mengerF, cellsN_zero]
      exact Set.mem_iUnion.2 ⟨0, 0, zero_mem_mengerLevel k, h0⟩

theorem mengerSponge_nonempty : mengerSponge.Nonempty :=
  ⟨0, Set.mem_iInter.2 zero_mem_mengerLevel⟩

-- 유계
theorem mengerSponge_ediam_ne_top : ediam mengerSponge ≠ ∞ := by
  have h : mengerSponge ⊆ Set.Icc 0 1 := Set.iInter_subset mengerLevel 0
  exact ((Metric.isBounded_Icc (0 : Fin 3 → ℝ) 1).subset h).ediam_ne_top

-- ===== 결론: 맹거 스펀지의 하우스도르프 차원 ≤ ln 20 / ln 3 =====
theorem mengerSponge_dimH_le : dimH mengerSponge ≤ ENNReal.ofReal mengerDim :=
  dimH_le_mengerDim mengerF mengerF_lipschitz mengerSponge_subset mengerSponge_ediam_ne_top

-- 유클리드 거리로 옮겨도 같다 (선형 동형은 차원을 보존)
theorem mengerSponge_euclid_dimH_le :
    dimH ((EuclideanSpace.equiv (Fin 3) ℝ).symm '' mengerSponge) ≤ ENNReal.ofReal mengerDim := by
  rw [ContinuousLinearEquiv.dimH_image]
  exact mengerSponge_dimH_le

-- ===== 13.3 전제: 맹거 스펀지의 3차원 부피는 0 =====

-- ln 20 / ln 3 < 3  (부록 G 1차의 menger_dim_bounds 뒷부분과 같은 증명)
theorem mengerDim_lt_three : mengerDim < 3 := by
  have h3 : 0 < Real.log 3 := Real.log_pos (by norm_num)
  rw [mengerDim, div_lt_iff₀ h3]
  have h1 : Real.log 20 < Real.log 27 := Real.log_lt_log (by norm_num) (by norm_num)
  have h27 : Real.log 27 = 3 * Real.log 3 := by
    rw [show (27 : ℝ) = 3 ^ 3 by norm_num, Real.log_pow]; norm_num
  linarith

-- 맹거 스펀지의 차원은 3보다 작다
theorem mengerSponge_dimH_lt_three : dimH mengerSponge < ((3 : ℝ≥0) : ℝ≥0∞) := by
  have h3 : ENNReal.ofReal mengerDim < ((3 : ℝ≥0) : ℝ≥0∞) := by
    have := (ENNReal.ofReal_lt_ofReal_iff (by norm_num : (0 : ℝ) < 3)).2 mengerDim_lt_three
    simpa using this
  exact lt_of_le_of_lt mengerSponge_dimH_le h3

-- 결론: 3차원 부피(르베그 측도) = 0
theorem mengerSponge_volume_zero : MeasureTheory.volume mengerSponge = 0 := by
  have h0 : μH[((3 : ℝ≥0) : ℝ)] mengerSponge = 0 :=
    hausdorffMeasure_of_dimH_lt mengerSponge_dimH_lt_three
  rw [← MeasureTheory.hausdorffMeasure_pi_real]
  simpa using h0

end VPMenger

#print axioms VPMenger.dimH_le_mengerDim         -- [propext, Classical.choice, Quot.sound]
#print axioms VPMenger.mengerSponge_dimH_le       -- [propext, Classical.choice, Quot.sound]
#print axioms VPMenger.mengerSponge_euclid_dimH_le  -- [propext, Classical.choice, Quot.sound]
#print axioms VPMenger.mengerSponge_volume_zero   -- [propext, Classical.choice, Quot.sound]
```

**Round 6 Code** (append immediately above `end VPMenger` in the second block of Round 5; place the bottom `#print` statements after the block)

```lean
-- ===== 하한 L1: 부호 사상 (무한 단어 → 스펀지의 점) =====

-- 단어 ω의 n번째 글자가 좌표 j에 보태는 몫: c_{ω n, j} · (1/3)^(n+1)
noncomputable def codeTerm (ω : ℕ → Fin 20) (j : Fin 3) (n : ℕ) : ℝ :=
  (cellsN (ω n) j : ℝ) * (1 / 3) ^ (n + 1)

theorem codeTerm_nonneg (ω : ℕ → Fin 20) (j : Fin 3) (n : ℕ) : 0 ≤ codeTerm ω j n := by
  unfold codeTerm
  positivity

theorem codeTerm_le (ω : ℕ → Fin 20) (j : Fin 3) (n : ℕ) :
    codeTerm ω j n ≤ 2 / 3 * (1 / 3 : ℝ) ^ n := by
  unfold codeTerm
  have hc : (cellsN (ω n) j : ℝ) ≤ 2 := by exact_mod_cast cellsN_le (ω n) j
  calc (cellsN (ω n) j : ℝ) * (1 / 3) ^ (n + 1) ≤ 2 * (1 / 3) ^ (n + 1) := by gcongr
    _ = 2 / 3 * (1 / 3 : ℝ) ^ n := by ring

theorem geom_summable : Summable (fun n : ℕ => 2 / 3 * (1 / 3 : ℝ) ^ n) :=
  (summable_geometric_of_lt_one (r := (1 / 3 : ℝ)) (by norm_num) (by norm_num)).mul_left (2 / 3)

theorem codeTerm_summable (ω : ℕ → Fin 20) (j : Fin 3) : Summable (codeTerm ω j) :=
  Summable.of_nonneg_of_le (codeTerm_nonneg ω j) (codeTerm_le ω j) geom_summable

-- 부호 사상: ω ↦ Σ c_{ω n} / 3^(n+1)
noncomputable def codeMap (ω : ℕ → Fin 20) : Fin 3 → ℝ :=
  fun j => ∑' n, codeTerm ω j n

theorem codeMap_mem_Icc (ω : ℕ → Fin 20) : codeMap ω ∈ Set.Icc 0 1 := by
  refine ⟨Pi.le_def.2 fun j => ?_, Pi.le_def.2 fun j => ?_⟩
  · simp only [Pi.zero_apply, codeMap]
    exact tsum_nonneg (codeTerm_nonneg ω j)
  · simp only [Pi.one_apply, codeMap]
    calc ∑' n, codeTerm ω j n ≤ ∑' n : ℕ, 2 / 3 * (1 / 3 : ℝ) ^ n :=
          (codeTerm_summable ω j).tsum_le_tsum (codeTerm_le ω j) geom_summable
      _ = 1 := by
          rw [(summable_geometric_of_lt_one (r := (1 / 3 : ℝ)) (by norm_num)
              (by norm_num)).tsum_mul_left (2 / 3),
            tsum_geometric_of_lt_one (by norm_num) (by norm_num)]
          norm_num

-- 첫 글자를 떼면: codeMap ω = f_{ω 0}(codeMap (나머지 단어))
theorem codeMap_succ (ω : ℕ → Fin 20) :
    codeMap ω = mengerF (ω 0) (codeMap (fun n => ω (n + 1))) := by
  funext j
  simp only [codeMap, mengerF, Pi.add_apply, Pi.smul_apply, smul_eq_mul]
  rw [(codeTerm_summable ω j).tsum_eq_zero_add]
  have h : ∀ n, codeTerm ω j (n + 1) = 3⁻¹ * codeTerm (fun n => ω (n + 1)) j n := by
    intro n
    unfold codeTerm
    ring
  simp only [h]
  rw [(codeTerm_summable (fun n => ω (n + 1)) j).tsum_mul_left 3⁻¹]
  unfold codeTerm
  ring

-- 모든 단계 안에 있다
theorem codeMap_mem_level : ∀ (k : ℕ) (ω : ℕ → Fin 20), codeMap ω ∈ mengerLevel k
  | 0, ω => codeMap_mem_Icc ω
  | k + 1, ω => by
      rw [codeMap_succ ω]
      show _ ∈ ⋃ i, mengerF i '' mengerLevel k
      exact Set.mem_iUnion.2 ⟨ω 0, _, codeMap_mem_level k (fun n => ω (n + 1)), rfl⟩

-- 결론: 모든 무한 단어는 스펀지의 점을 가리킨다
theorem codeMap_mem_sponge (ω : ℕ → Fin 20) : codeMap ω ∈ mengerSponge :=
  Set.mem_iInter.2 fun k => codeMap_mem_level k ω

-- ===== 하한 L2: 단어 공간의 균등 측도 =====

-- 글자 20개에 각 1/20
noncomputable def unif : Measure (Fin 20) := (20 : ℝ≥0∞)⁻¹ • Measure.count

instance unif_isProb : IsProbabilityMeasure unif := by
  rw [isProbabilityMeasure_iff]
  simp only [unif, Measure.smul_apply, smul_eq_mul]
  rw [← Finset.coe_univ, Measure.count_apply_finset, Finset.card_univ, Fintype.card_fin]
  push_cast
  exact ENNReal.inv_mul_cancel (by norm_num) (by simp)

theorem unif_singleton (a : Fin 20) : unif {a} = (20 : ℝ≥0∞)⁻¹ := by
  simp only [unif, Measure.smul_apply, smul_eq_mul, Measure.count_singleton, mul_one]

-- 무한 단어 공간 위의 곱측도
noncomputable def codeMeasure : Measure (ℕ → Fin 20) :=
  Measure.infinitePi (fun _ : ℕ => unif)

instance codeMeasure_isProb : IsProbabilityMeasure codeMeasure := by
  unfold codeMeasure
  infer_instance

-- 앞 n글자가 w와 같은 단어들 (원통)
def cyl (n : ℕ) (w : ℕ → Fin 20) : Set (ℕ → Fin 20) :=
  Set.pi (Finset.range n : Set ℕ) (fun k => {w k})

-- 원통의 질량 = (1/20)^n
theorem codeMeasure_cyl (n : ℕ) (w : ℕ → Fin 20) :
    codeMeasure (cyl n w) = ((20 : ℝ≥0∞)⁻¹) ^ n := by
  rw [codeMeasure, cyl, Measure.infinitePi_pi]
  · simp [unif_singleton]
  · intro i _
    exact measurableSet_singleton _

-- 부호 사상은 가측
theorem codeTerm_measurable (j : Fin 3) (n : ℕ) :
    Measurable (fun ω : ℕ → Fin 20 => codeTerm ω j n) :=
  (measurable_of_finite (fun a : Fin 20 => (cellsN a j : ℝ) * (1 / 3) ^ (n + 1))).comp
    (measurable_pi_apply n)

theorem codeMap_measurable : Measurable codeMap := by
  refine Measurable.of_eval fun j => ?_
  refine measurable_of_tendsto_metrizable
    (f := fun N ω => ∑ n ∈ Finset.range N, codeTerm ω j n)
    (fun N => Finset.measurable_sum _ fun n _ => codeTerm_measurable j n) ?_
  exact tendsto_pi_nhds.2 fun ω => (codeTerm_summable ω j).hasSum.tendsto_sum_nat

-- 스펀지 위로 옮긴 측도: 스펀지 전체의 질량은 1 이상
theorem one_le_spongeMeasure : 1 ≤ codeMeasure.map codeMap mengerSponge := by
  have h : codeMap ⁻¹' mengerSponge = Set.univ := Set.eq_univ_of_forall codeMap_mem_sponge
  calc (1 : ℝ≥0∞) = codeMeasure (codeMap ⁻¹' mengerSponge) := by rw [h, measure_univ]
    _ ≤ codeMeasure.map codeMap mengerSponge :=
        Measure.le_map_apply codeMap_measurable.aemeasurable _

-- ===== 하한 L3: 격자 번호와 칸 세기 =====

theorem geom_tsum : ∑' n : ℕ, 2 / 3 * (1 / 3 : ℝ) ^ n = 1 := by
  rw [(summable_geometric_of_lt_one (r := (1 / 3 : ℝ)) (by norm_num)
      (by norm_num)).tsum_mul_left (2 / 3),
    tsum_geometric_of_lt_one (by norm_num) (by norm_num)]
  norm_num

-- 앞 n글자가 정하는 격자 번호 (좌표별 3진수): M(n+1) = 3·M(n) + 글자
def gridIdx : ℕ → (ℕ → Fin 20) → Fin 3 → ℕ
  | 0, _, _ => 0
  | n + 1, ω, j => 3 * gridIdx n ω j + cellsN (ω n) j

-- 격자 번호가 같으면 앞 n글자가 같다
theorem gridIdx_inj : ∀ (n : ℕ) (ω ω' : ℕ → Fin 20),
    gridIdx n ω = gridIdx n ω' → ∀ k < n, ω k = ω' k
  | 0, _, _, _, k, hk => absurd hk (Nat.not_lt_zero k)
  | n + 1, ω, ω', h, k, hk => by
      have hc : ∀ j, cellsN (ω n) j = cellsN (ω' n) j ∧ gridIdx n ω j = gridIdx n ω' j := by
        intro j
        have h1 := congrFun h j
        simp only [gridIdx] at h1
        have h2 := cellsN_le (ω n) j
        have h3 := cellsN_le (ω' n) j
        omega
      rcases Nat.lt_succ_iff_lt_or_eq.1 hk with hk' | rfl
      · exact gridIdx_inj n ω ω' (funext fun j => (hc j).2) k hk'
      · exact cellsN_injective (funext fun j => (hc j).1)

-- 앞 n항의 합 = 격자 번호 / 3^n
theorem prefix_sum_eq : ∀ (n : ℕ) (ω : ℕ → Fin 20) (j : Fin 3),
    ∑ k ∈ Finset.range n, codeTerm ω j k = (gridIdx n ω j : ℝ) * (1 / 3) ^ n
  | 0, ω, j => by simp [gridIdx]
  | n + 1, ω, j => by
      rw [Finset.sum_range_succ, prefix_sum_eq n ω j]
      simp only [gridIdx, codeTerm]
      push_cast
      ring

-- 부호 점은 자기 격자 칸 [M/3^n, M/3^n + 1/3^n] 안에 있다
theorem codeMap_bounds (n : ℕ) (ω : ℕ → Fin 20) (j : Fin 3) :
    (gridIdx n ω j : ℝ) * (1 / 3) ^ n ≤ codeMap ω j ∧
      codeMap ω j ≤ (gridIdx n ω j : ℝ) * (1 / 3) ^ n + (1 / 3) ^ n := by
  have hsplit := (codeTerm_summable ω j).sum_add_tsum_nat_add n
  rw [prefix_sum_eq] at hsplit
  have htail0 : 0 ≤ ∑' k, codeTerm ω j (k + n) :=
    tsum_nonneg fun k => codeTerm_nonneg ω j (k + n)
  have htail1 : ∑' k, codeTerm ω j (k + n) ≤ (1 / 3) ^ n := by
    calc ∑' k, codeTerm ω j (k + n)
        ≤ ∑' k : ℕ, (1 / 3 : ℝ) ^ n * (2 / 3 * (1 / 3) ^ k) :=
          ((summable_nat_add_iff n).2 (codeTerm_summable ω j)).tsum_le_tsum
            (fun k => (codeTerm_le ω j (k + n)).trans_eq (by ring))
            (geom_summable.mul_left _)
      _ = (1 / 3) ^ n := by
          rw [geom_summable.tsum_mul_left ((1 / 3 : ℝ) ^ n), geom_tsum, mul_one]
  have hc : codeMap ω j = ∑' k, codeTerm ω j k := rfl
  constructor <;> linarith

-- 기준 칸 g에서 좌표마다 d - 2 만큼 떨어진 칸에 앞 n글자가 놓이는 단어들
def gridCell (n : ℕ) (g : Fin 3 → ℕ) (d : Fin 3 → Fin 5) : Set (ℕ → Fin 20) :=
  {ω | ∀ j, gridIdx n ω j + 2 = g j + (d j : ℕ)}

-- 그런 단어들은 원통 하나 안에 들어가므로 측도 ≤ 20^(-n)
theorem codeMeasure_gridCell_le (n : ℕ) (g : Fin 3 → ℕ) (d : Fin 3 → Fin 5) :
    codeMeasure (gridCell n g d) ≤ ((20 : ℝ≥0∞)⁻¹) ^ n := by
  rcases (gridCell n g d).eq_empty_or_nonempty with he | ⟨ω1, hω1⟩
  · rw [he, measure_empty]
    exact zero_le
  · rw [← codeMeasure_cyl n ω1]
    apply measure_mono
    intro ω hω
    simp only [gridCell, Set.mem_setOf_eq] at hω hω1
    have hg : gridIdx n ω = gridIdx n ω1 := funext fun j => by
      have h1 := hω j
      have h2 := hω1 j
      omega
    simp only [cyl, Set.mem_pi, Finset.coe_range, Set.mem_Iio, Set.mem_singleton_iff]
    intro k hk
    exact gridIdx_inj n ω ω1 hg k hk

-- 세기: 지름 ≤ 3^(-n) 인 집합에 점이 떨어지는 단어들의 측도 ≤ 125 · 20^(-n)
theorem codeMeasure_preimage_le (n : ℕ) (V : Set (Fin 3 → ℝ))
    (hV : ∀ x ∈ V, ∀ y ∈ V, dist x y ≤ (1 / 3) ^ n) :
    codeMeasure (codeMap ⁻¹' V) ≤ 125 * ((20 : ℝ≥0∞)⁻¹) ^ n := by
  rcases (codeMap ⁻¹' V).eq_empty_or_nonempty with he | ⟨ω0, hω0⟩
  · rw [he, measure_empty]
    exact zero_le
  have hp : (0 : ℝ) < (1 / 3) ^ n := by positivity
  -- 격자 번호는 좌표마다 기준 단어 ω0의 것과 2 이하로 차이 난다
  have hclose : ∀ ω ∈ codeMap ⁻¹' V, ∀ j,
      gridIdx n ω j ≤ gridIdx n ω0 j + 2 ∧ gridIdx n ω0 j ≤ gridIdx n ω j + 2 := by
    intro ω hω j
    have hd := (dist_le_pi_dist (codeMap ω) (codeMap ω0) j).trans (hV _ hω _ hω0)
    rw [Real.dist_eq, abs_le] at hd
    obtain ⟨a1, a2⟩ := codeMap_bounds n ω j
    obtain ⟨b1, b2⟩ := codeMap_bounds n ω0 j
    constructor
    · have h1 : (gridIdx n ω j : ℝ) * (1 / 3) ^ n
          ≤ ((gridIdx n ω0 j : ℝ) + 2) * (1 / 3) ^ n := by linarith
      exact_mod_cast le_of_mul_le_mul_right h1 hp
    · have h1 : (gridIdx n ω0 j : ℝ) * (1 / 3) ^ n
          ≤ ((gridIdx n ω j : ℝ) + 2) * (1 / 3) ^ n := by linarith
      exact_mod_cast le_of_mul_le_mul_right h1 hp
  -- 그래서 단어들은 125개 칸 묶음 안에 있다
  have hcover : codeMap ⁻¹' V ⊆ ⋃ d : Fin 3 → Fin 5, gridCell n (gridIdx n ω0) d := by
    intro ω hω
    refine Set.mem_iUnion.2
      ⟨fun j => ⟨gridIdx n ω j + 2 - gridIdx n ω0 j, by have := hclose ω hω j; omega⟩, ?_⟩
    simp only [gridCell, Set.mem_ofPred_eq, Fin.val_mk]
    intro j
    have := hclose ω hω j
    omega
  calc codeMeasure (codeMap ⁻¹' V)
      ≤ codeMeasure (⋃ d : Fin 3 → Fin 5, gridCell n (gridIdx n ω0) d) := measure_mono hcover
    _ ≤ ∑ d : Fin 3 → Fin 5, codeMeasure (gridCell n (gridIdx n ω0) d) :=
        measure_iUnion_fintype_le _ _
    _ ≤ ∑ _d : Fin 3 → Fin 5, ((20 : ℝ≥0∞)⁻¹) ^ n :=
        Finset.sum_le_sum fun d _ => codeMeasure_gridCell_le n _ d
    _ = 125 * ((20 : ℝ≥0∞)⁻¹) ^ n := by
        simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fun, Fintype.card_fin,
          nsmul_eq_mul]
        norm_num

-- ===== 하한 L4: 질량 분포 원리로 마무리 =====

-- (1/3)^s = 1/20 을 ℝ≥0∞ 에서
theorem third_rpow_ennreal : ((3 : ℝ≥0∞)⁻¹) ^ mengerDim = (20 : ℝ≥0∞)⁻¹ := by
  have h := congrArg (fun x : ℝ≥0 => (x : ℝ≥0∞)) third_rpow_mengerDim
  simpa [ENNReal.coe_rpow_of_nonneg _ mengerDim_nonneg, ENNReal.coe_inv] using h

-- 질량 상한: 지름 ≤ 1/3 인 모든 집합 t 에서 μ(t) ≤ 2500 · diam(t)^s
theorem spongeMeasure_le (t : Set (Fin 3 → ℝ)) (ht : ediam t ≤ 3⁻¹) :
    codeMeasure.map codeMap t ≤ 2500 * ediam t ^ mengerDim := by
  have hcl : codeMeasure.map codeMap t ≤ codeMeasure (codeMap ⁻¹' closure t) := by
    calc codeMeasure.map codeMap t ≤ codeMeasure.map codeMap (closure t) :=
          measure_mono subset_closure
      _ = codeMeasure (codeMap ⁻¹' closure t) :=
          Measure.map_apply codeMap_measurable isClosed_closure.measurableSet
  have hdiam : ediam (closure t) = ediam t := by rw [Metric.ediam_closure]
  -- 지름 ≤ 3^(-n) 이면 측도 ≤ 125 · 20^(-n)
  have hbound : ∀ n : ℕ, ediam t ≤ ENNReal.ofReal ((1 / 3) ^ n) →
      codeMeasure.map codeMap t ≤ 125 * ((20 : ℝ≥0∞)⁻¹) ^ n := by
    intro n hn
    refine hcl.trans (codeMeasure_preimage_le n _ fun x hx y hy => ?_)
    have h1 : edist x y ≤ ENNReal.ofReal ((1 / 3) ^ n) :=
      (Metric.edist_le_ediam_of_mem hx hy).trans (hdiam.trans_le hn)
    exact (edist_le_ofReal (by positivity)).1 h1
  rcases eq_or_ne (ediam t) 0 with h0 | h0
  · -- 지름 0: 모든 n 에서 측도 ≤ 125 · 20^(-n) 이므로 측도 0
    have hlim : Tendsto (fun n : ℕ => 125 * ((20 : ℝ≥0∞)⁻¹) ^ n) atTop (𝓝 0) := by
      have := ENNReal.Tendsto.const_mul
        (ENNReal.tendsto_pow_atTop_nhds_zero_of_lt_one (r := (20 : ℝ≥0∞)⁻¹) (by simp))
        (Or.inr (by simp : (125 : ℝ≥0∞) ≠ ⊤))
      simpa using this
    have hz : codeMeasure.map codeMap t ≤ 0 :=
      ge_of_tendsto' hlim fun n => hbound n (by rw [h0]; exact zero_le)
    exact hz.trans zero_le
  · -- 지름 > 0: 3^(-(n+1)) < 지름 ≤ 3^(-n) 인 n 을 고른다
    have hfin : ediam t ≠ ⊤ := ne_top_of_le_ne_top (by simp) ht
    have hst : ediam t = ENNReal.ofReal (ediam t).toReal := (ENNReal.ofReal_toReal hfin).symm
    have hr0 : 0 < (ediam t).toReal := ENNReal.toReal_pos h0 hfin
    have hr3 : (ediam t).toReal ≤ 3⁻¹ := by
      have := ENNReal.toReal_mono (by simp) ht
      simpa using this
    classical
    have hex : ∃ m : ℕ, (3⁻¹ : ℝ) ^ m < (ediam t).toReal :=
      exists_pow_lt_of_lt_one hr0 (by norm_num)
    have hm0 := Nat.find_spec hex
    have hpos : Nat.find hex ≠ 0 := by
      intro h
      rw [h, pow_zero] at hm0
      linarith
    obtain ⟨n, hn⟩ := Nat.exists_eq_succ_of_ne_zero hpos
    have hlow : (3⁻¹ : ℝ) ^ (n + 1) < (ediam t).toReal := by
      rw [hn] at hm0
      exact hm0
    have hup : (ediam t).toReal ≤ (3⁻¹ : ℝ) ^ n := not_lt.1 (Nat.find_min hex (by omega))
    -- 측도 ≤ 125 · 20^(-n)
    have h1 : codeMeasure.map codeMap t ≤ 125 * ((20 : ℝ≥0∞)⁻¹) ^ n := by
      refine hbound n ?_
      rw [hst]
      exact ENNReal.ofReal_le_ofReal (by simpa [one_div] using hup)
    -- 3^(-(n+1)) ≤ 지름
    have hq : (3 : ℝ≥0∞)⁻¹ ^ (n + 1) ≤ ediam t := by
      have e : ENNReal.ofReal ((3⁻¹ : ℝ) ^ (n + 1)) = (3 : ℝ≥0∞)⁻¹ ^ (n + 1) := by
        rw [ENNReal.ofReal_pow (by norm_num : (0 : ℝ) ≤ 3⁻¹),
          ENNReal.ofReal_inv_of_pos (by norm_num : (0 : ℝ) < 3)]
        simp
      rw [← e, hst]
      exact ENNReal.ofReal_le_ofReal hlow.le
    -- (3^(-(n+1)))^s = 20^(-(n+1))
    have e2 : ((3 : ℝ≥0∞)⁻¹ ^ (n + 1)) ^ mengerDim = ((20 : ℝ≥0∞)⁻¹) ^ (n + 1) := by
      calc ((3 : ℝ≥0∞)⁻¹ ^ (n + 1)) ^ mengerDim
          = ((3 : ℝ≥0∞)⁻¹ ^ ((n + 1 : ℕ) : ℝ)) ^ mengerDim := by rw [ENNReal.rpow_natCast]
        _ = (3 : ℝ≥0∞)⁻¹ ^ (((n + 1 : ℕ) : ℝ) * mengerDim) := by rw [ENNReal.rpow_mul]
        _ = ((3 : ℝ≥0∞)⁻¹ ^ mengerDim) ^ ((n + 1 : ℕ) : ℝ) := by
            rw [mul_comm, ENNReal.rpow_mul]
        _ = ((20 : ℝ≥0∞)⁻¹) ^ (n + 1) := by rw [third_rpow_ennreal, ENNReal.rpow_natCast]
    have hkey : ((20 : ℝ≥0∞)⁻¹) ^ (n + 1) ≤ ediam t ^ mengerDim := by
      rw [← e2]
      exact ENNReal.rpow_le_rpow hq mengerDim_nonneg
    -- 125 · 20^(-n) = 2500 · 20^(-(n+1))
    have e3 : (2500 : ℝ≥0∞) * ((20 : ℝ≥0∞)⁻¹) ^ (n + 1) = 125 * ((20 : ℝ≥0∞)⁻¹) ^ n := by
      rw [pow_succ, show (2500 : ℝ≥0∞) = 125 * 20 by norm_num, mul_assoc,
        mul_comm (20 : ℝ≥0∞), mul_assoc,
        ENNReal.inv_mul_cancel (by norm_num : (20 : ℝ≥0∞) ≠ 0) (by simp : (20 : ℝ≥0∞) ≠ ⊤),
        mul_one]
    calc codeMeasure.map codeMap t ≤ 125 * ((20 : ℝ≥0∞)⁻¹) ^ n := h1
      _ = 2500 * ((20 : ℝ≥0∞)⁻¹) ^ (n + 1) := e3.symm
      _ ≤ 2500 * ediam t ^ mengerDim := by gcongr

-- ===== 하한: 맹거 스펀지의 하우스도르프 차원 ≥ ln 20 / ln 3 =====
theorem mengerSponge_dimH_ge : ENNReal.ofReal mengerDim ≤ dimH mengerSponge := by
  have hs := mengerDim_nonneg
  -- 질량 분포 원리: (1/2500)·μ ≤ μH[s]
  have hle : ((2500 : ℝ≥0∞)⁻¹ • codeMeasure.map codeMap) ≤ μH[mengerDim] := by
    refine Measure.le_hausdorffMeasure mengerDim _ 3⁻¹ (by simp) fun t ht => ?_
    rw [Measure.smul_apply, smul_eq_mul]
    calc (2500 : ℝ≥0∞)⁻¹ * codeMeasure.map codeMap t
        ≤ 2500⁻¹ * (2500 * ediam t ^ mengerDim) := by have := spongeMeasure_le t ht; gcongr
      _ = ediam t ^ mengerDim := by
          rw [← mul_assoc,
            ENNReal.inv_mul_cancel (by norm_num : (2500 : ℝ≥0∞) ≠ 0)
              (by simp : (2500 : ℝ≥0∞) ≠ ⊤), one_mul]
  -- 스펀지의 s차원 하우스도르프 측도 ≥ 1/2500 > 0
  have hpos : μH[mengerDim] mengerSponge ≠ 0 := by
    have h1 : (2500 : ℝ≥0∞)⁻¹ ≤ μH[mengerDim] mengerSponge := by
      calc (2500 : ℝ≥0∞)⁻¹ = 2500⁻¹ * 1 := (mul_one _).symm
        _ ≤ 2500⁻¹ * codeMeasure.map codeMap mengerSponge :=
            by have := one_le_spongeMeasure; gcongr
        _ = ((2500 : ℝ≥0∞)⁻¹ • codeMeasure.map codeMap) mengerSponge := by
            rw [Measure.smul_apply, smul_eq_mul]
        _ ≤ μH[mengerDim] mengerSponge := hle mengerSponge
    exact (lt_of_lt_of_le (by simp) h1).ne'
  have h := le_dimH_of_hausdorffMeasure_ne_zero (s := mengerSponge)
    (d := Real.toNNReal mengerDim) (by rw [Real.coe_toNNReal _ hs]; exact hpos)
  exact h

-- ===== 최종: 맹거 스펀지의 하우스도르프 차원 = 정확히 ln 20 / ln 3 =====
theorem mengerSponge_dimH_eq : dimH mengerSponge = ENNReal.ofReal mengerDim :=
  le_antisymm mengerSponge_dimH_le mengerSponge_dimH_ge

theorem mengerSponge_euclid_dimH_eq :
    dimH ((EuclideanSpace.equiv (Fin 3) ℝ).symm '' mengerSponge) = ENNReal.ofReal mengerDim := by
  rw [ContinuousLinearEquiv.dimH_image]
  exact mengerSponge_dimH_eq

-- ===== 13.3 다른 절반: 2차원 넓이는 무한 =====
theorem mengerDim_gt_two : 2 < mengerDim := by
  have h3 : 0 < Real.log 3 := Real.log_pos (by norm_num)
  rw [mengerDim, lt_div_iff₀ h3]
  have h1 : Real.log 9 < Real.log 20 := Real.log_lt_log (by norm_num) (by norm_num)
  have h9 : Real.log 9 = 2 * Real.log 3 := by
    rw [show (9 : ℝ) = 3 ^ 2 by norm_num, Real.log_pow]; norm_num
  linarith

theorem mengerSponge_area_infinite : μH[((2 : ℝ≥0) : ℝ)] mengerSponge = ∞ := by
  apply hausdorffMeasure_of_lt_dimH
  rw [mengerSponge_dimH_eq]
  have := (ENNReal.ofReal_lt_ofReal_iff
    (by linarith [mengerDim_gt_two] : (0 : ℝ) < mengerDim)).2 mengerDim_gt_two
  simpa using this

-- (end VPMenger 뒤)
#print axioms VPMenger.codeMap_mem_sponge          -- [propext, Classical.choice, Quot.sound]
#print axioms VPMenger.codeMeasure_cyl             -- [propext, Classical.choice, Quot.sound]
#print axioms VPMenger.one_le_spongeMeasure        -- [propext, Classical.choice, Quot.sound]
#print axioms VPMenger.codeMeasure_preimage_le     -- [propext, Classical.choice, Quot.sound]
#print axioms VPMenger.mengerSponge_dimH_eq        -- [propext, Classical.choice, Quot.sound]
#print axioms VPMenger.mengerSponge_euclid_dimH_eq -- [propext, Classical.choice, Quot.sound]
#print axioms VPMenger.mengerSponge_area_infinite  -- [propext, Classical.choice, Quot.sound]
```

Each block is pasted and run separately. In the Round 2-4 blocks, section-marker comments were added to the passing originals, and only identifiers containing proper names were changed to generic names (only names changed, so the proof content is identical). Theorems removed from VP in Version 1.7 (duplication counting in Round 2, information content in Round 3) were excised, and the remaining theorems do not depend on the excised ones.

**Unformalized Parts**
- ②-⑥: Interacting 4D quantum field theory has not yet been constructed with mathematical rigor, so its propositions cannot be stated in Lean.
- General Moran theorem (arbitrary self-similar sets satisfying the open set condition): The single case of the Menger sponge was verified up to equality in Round 6, but the general form was not formalized. Only the Menger sponge is needed for VP. The lemma structure for the general form is in the document "Moran's Theorem Formalization Blueprint".
- Inaccessibility theorem (7-6′) and Prime Designator theorems (7-7, 7-11): Verification stopped at the root result, the undecidability of the halting problem. Chaitin's constant and algorithmic randomness were not found in the same file list.
- [VP Definition] entries are definitions and therefore not subjects of proof.

