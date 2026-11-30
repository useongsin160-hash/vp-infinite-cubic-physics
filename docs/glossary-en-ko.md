# VP Infinite-Cubic Physics (Pure Edition) v2.0 - English Translation Glossary & Style Guide

This glossary governs the complete English translation of `반영/VP 무량 입방 물리학 (순수판) 판 2.0.md` into `반영/VP Infinite-Cubic Physics (Pure Edition) v2.0.md`. Every bundle translator MUST adhere strictly to every mapping and style rule below.

## 1. Style & Integrity Rules

1. **Tone**: Crisp, direct, declarative theoretical-physics monograph prose (arXiv style), mirroring the short, punchy declarative Korean sentences of v2.0. Never pad, embellish, summarize, or omit any sentence, bullet, parenthetical, or table row.
2. **No em-dash (U+2014)**: NEVER use `—` (U+2014). Use colons `:`, parentheses `(...)`, commas, periods, or spaced hyphens ` - ` where needed. Use Unicode minus `−` in mathematical prose expressions matching v2.0.
3. **Math & Structural Parity**:
   - Preserve EVERY `$$...$$` display math block count, order, and mathematical expression verbatim, translating ONLY Korean strings inside `\text{...}` according to Section 5 below.
   - Preserve EVERY `\tag{...}` equation label (`1-1`..`S-6`, `12-a`..`14-d`, `2-c′`, `7-6′`, `7-6″`), equation reference (`(1-i)`, `(6-n)`, etc.), section number (`0.1`..`16`, `F.1`..`F.7`), `H1`..`H34`, `A1`..`A5`, and `①`..`⑦` division markers identically.
   - Preserve EVERY Markdown heading level (`#`..`####`), blank line structure, blockquote (`>`), callout (`> [!warning]`, `> [!note]`), Mermaid diagram structure, and Markdown table column/row count identically.
   - Preserve ALL numbers, significant figures, scientific notation, and SI units identically.
4. **No Korean Hangul Residual**: Output MUST contain zero Korean Hangul characters (`가-힣`), EXCEPT explicit etymological/cultural glosses where the original text specifically explains Korean characters/units:
   - `1.1` etymology of *Muryang* (`무량`, 無量) and *Ipbang* (`입방`, 立方)
   - `F.1` Korean Large-Number Units table (romanized Korean names + optional brief gloss)

## 2. Document Metadata & Structural Labels

| Korean | English |
|---|---|
| VP 무량 입방 물리학 (순수판) | VP Infinite-Cubic Physics (Pure Edition) |
| 판 2.0 · 2026-11-30 · 남은 설계 미결: 없음 | Version 2.0 · 2026-11-30 · Remaining design open questions: none |
| 공리 A1~A5 | Axiom A1..A5 |
| 가정 H1~H34 | Assumption H1..H34 |
| 정리 1~12 | Theorem 1..12 |
| 0장, 3장, …, 16장 | Chapter 0, Chapter 3, …, Chapter 16 (`Ch. N` allowed in compact table cells) |
| 0.2절, 3.2절 등 | Section 0.2, Section 3.2, etc. (or bare `3.2` when bare in Korean) |
| 부록 A~G | Appendix A..G |
| 판 내역 | Revision history |

## 3. Section 0.1 Evidence Tags (Exact Strings)

| Korean Tag | English Tag |
|---|---|
| `[현실]` | `[Reality]` |
| `[현실 추정]` | `[Reality Estimate]` |
| `[현실 착안]` | `[Reality-Inspired]` |
| `[VP 정의]` | `[VP Definition]` |
| `[VP 해석]` | `[VP Interpretation]` |
| `[VP 확장]` | `[VP Extension]` |
| `[현실 계산]` | `[Reality Calculation]` |
| `[유도]` | `[Derivation]` |
| `[현실: Lean 검증]` | `[Reality: Lean-Verified]` |

Preserve `+`, `,`, and `:` tag combinations identically (e.g., `[Reality + VP Definition]`, `[Derivation, Assumption H3]`, `[Reality Calculation: active mass density basis]`).

## 4. Core VP Terminology (Fixed 1-to-1 Mappings)

### 4.1 Seven Divisions (분과 = Division)
- `① 슈페리어 텐서 타키온 방정식` -> `① Superior Tensor Tachyon Equation`
- `② 익스테리어 게이지 포톤 방정식` -> `② Exterior Gauge Photon Equation`
- `③ 포스테리어 스칼라 보손 방정식` -> `③ Posterior Scalar Boson Equation`
- `④ 인테리어 매트릭스 글루온 방정식` -> `④ Interior Matrix Gluon Equation`
- `⑤ 앤티리어 스피너 포지트론 방정식` -> `⑤ Anterior Spinor Positron Equation`
- `⑥ 얼티리어 플로우 고스트 방정식` -> `⑥ Ulterior Flow Ghost Equation`
- `⑦ 인지의 이데아` -> `⑦ Idea of Cognition`

### 4.2 Spaces, Layers, Designators
- `영역` (`Ω`) -> `domain`
- `모공간` -> `parent space`
- `기본 공간` -> `base space`
- `연장 공간` -> `extended space`
- `비운 영역` / `비운 영역 기본값` -> `emptied domain` / `emptied-domain default`
- `흰 공간` -> `white space`
- `다중 세계` / `활성 세계` -> `multiple worlds` / `active worlds`
- `지정자` (`s, t`) -> `designator`
- `원지정자` (`𝔄`) -> `Prime Designator`
- `상위 지정자` (`𝔅`) -> `Higher Designator`
- `층위` -> `layer` (`원시 층 (UV)` = `primitive layer (UV)`, `정제 층 (IR)` = `refined layer (IR)`)
- `자리` (in 2.1 table column, distinct from `층위`) -> `position`
- `원판 이론` / `유효 이론` -> `bare theory` / `effective theory`
- `편입` / `편입되다` -> `incorporation` / `be incorporated`
- `원자 세포` -> `atomic cell`
- `격자` / `시공간 격자` / `칸` -> `lattice` / `spacetime lattice` / `cell` (or `lattice site` where counting sites `N_site`)

### 4.3 Walls, Sheets, and Kinks (Strictly Distinguish!)
- `덩어리` / `덩어리 영역` -> `bulk` / `bulk domain`
- `박판` / `박판 영역` -> `sheet` / `sheet domain`
- `덩어리 벽` -> `bulk wall`
- `판` -> `sheet`
- `온 킹크` -> `full kink`
- `절반 킹크` -> `half-kink`
- `반킹크` / `반막` -> `anti-kink` / `anti-brane`
- `가장자리가 있는 판` -> `sheet with an edge` (or `edged sheet`)
- `끝없는 판` -> `infinite sheet`
- `닫힌 판` / `닫힌 벽` -> `closed sheet` / `closed wall`
- `꺾임선` -> `crease line`
- `평형 꼴` -> `equilibrium shape`
- `벽 전하` (`q_Ω`) -> `wall charge`
- `벽의 세계부피` (`W`) -> `wall worldvolume`

### 4.4 Ledger, Vacuum, Fields, and Switches
- `장부` / `장부 원칙` / `장부 분리` / `장부 거래` -> `ledger` / `Ledger Principle` / `ledger separation` / `ledger transaction`
- `VP 저장고` -> `VP reservoir`
- `내용물` -> `contents`
- `지지 인자` (`Θ_Ω`) -> `support factor`
- `장력 함수` (`𝒱`) -> `tension function`
- `영역 장력` (`τ_Ω`) / `기본 공간의 장력` (`τ`) -> `domain tension` / `base-space tension`
- `맨 진공 에너지` (`ρ₀`) -> `bare vacuum energy`
- `스위치` / `끄는 비용` -> `switch` / `switch-off cost`
- `바일 지정` (`w_s`) -> `Weyl specification`
- `비움` (`b_s`) -> `emptying`
- `걷어냄` (`6-n`) -> `clearing` (MUST remain distinct from `비움` = `emptying`!)
- `열역학 차원` (`d_S`, `δ_S`) / `열 원` -> `thermodynamic dimension` / `thermal circle`
- `조광` / `과구동` / `조광비` -> `dimming` / `overdriving` / `dimming ratio`
- `기울기 힘` -> `gradient force`
- `암흑 모드` -> `dark mode`
- `선행 반향` -> `advanced echo`
- `박판 절단` / `존재 절단` / `전자기 절단` / `글루온 절단` -> `sheet-cutting` (or `sheet cut`) / `existence cut` / `electromagnetic cut` / `gluon cut`
- `곧은 참격` / `굽은 참격` -> `straight slash` / `curved slash`
- `공간의 흉터` -> `scar in space`
- `타키온 물질` / `타키온 물질화` -> `tachyon matter` / `tachyon materialization`
- `회수` / `방출` (4-f energy modes) -> `reclamation` / `release`
- `페이크온` -> `fakeon`
- `수여 비율` / `ρ 매개변수` (`ρ_ew`) -> `ρ parameter (rho parameter)`
- `고스트의 고스트 사다리` -> `ghost-of-ghost ladder`
- `가상 입자` (`VP`) / `VP 점유율` -> `virtual particle (VP)` / `VP occupancy`

### 4.5 Cognition, Authority, and Computation (Ch. 10-13)
- `집행권` (`X_s`) / `집행권자` -> `enforcement authority` / `enforcer` (or `holder of enforcement authority`)
- `대항권` (`χ_s^(j)`) / `대항항` -> `countering authority` / `counterterm`
- `붙잡음` / `붙잡는다` -> `holding` / `holds`
- `고정한다` -> `fixes`
- `인지 술어` (`𝒫_s`) -> `cognition predicate`
- `인지 부하` (`Λ_s`) / `인지 용량` (`Λ_s^max`) -> `cognitive load` / `cognitive capacity`
- `이해량` (`n_i`) / `자기 이해` (`n^own`) / `빌린 이해` (`n^lent`) -> `comprehension` / `self-comprehension` / `borrowed comprehension`
- `오라클 접속` -> `oracle access`
- `상수 유지 항` (`K_hold`) -> `constant-holding term`
- `기술량` -> `description length`
- `대치` -> `stalemate`
- `지배` / `지배권 없음` -> `domination` (`\text{Dom}`) / `no authority`
- `관련 방향` / `무관 방향` / `경계 방향` -> `relevant direction` / `irrelevant direction` / `marginal direction`
- `채널` -> `channel`
- `밑천` (13.4 원시 편집의 밑천) -> `budget` (or `resource`)
- `자기 곱 공간` (`Y_k`) -> `self-product space`
- `맹거 스펀지` -> `Menger sponge`
- `카탈랑-메르센 사다리` -> `Catalan-Mersenne ladder`
- `현실과 갈라지는 지점` -> `point of divergence from reality`
- `설계값` / `영역 설계값` -> `design value` / `domain design value`
- `제논 시간` (`t_Z`) / `제논 영역` -> `Zeno time` / `Zeno regime`
- `성장 시간` (`t_g`) / `기준 부피` (`V_1`) -> `growth time` / `reference volume`

### 4.6 Korean Large-Number Units (F.1-F.3)
- Keep traditional Korean unit names romanized with SI values in parentheses where used: `jae` (`10⁴⁴`), `geuk` (`10⁴⁸`), `hanghasa` (`10⁵²`), `aseunggi` (`10⁵⁶`), `nayuta` (`10⁶⁰`), `bulgasaui` (`10⁶⁴`), `muryangdaesu` (`10⁶⁸`).

## 5. Subscripts, Superscripts, and LaTeX `\text{...}` Mappings

### 5.1 Standardized Subscripts / Superscripts (Prose & Math)
- `𝔈_안, 𝔈_밖` -> `𝔈_in, 𝔈_out` (`\mathfrak{E}_{\text{in}}`, `\mathfrak{E}_{\text{out}}`)
- `t_Ω^수명` -> `t_Ω^life` (`t_\Omega^{\text{life}}`)
- `Δ^극 밖` -> `Δ^off-pole` (`\Delta^{\text{off-pole}}`)
- `T^내용물`, `T^잔여`, `T^영역` -> `T^cont`, `T^res`, `T^dom` (`^{\text{cont}}`, `^{\text{res}}`, `^{\text{dom}}`)
- `S_열` -> `S_th` (`S_{\text{th}}`)
- `E_절단` -> `E_cut` (`E_{\text{cut}}`)
- `E_k^벽` -> `E_k^wall` (`E_k^{\text{wall}}`)
- `N_면` -> `N_face`
- `m_핵`, `n_핵` (if any) -> `m_nuc`, `n_nuc`

### 5.2 Standard Translations for Korean Inside LaTeX `\text{...}`
- `\text{(1) 중력 [현실]}` -> `\text{(1) Gravity [Reality]}`
- `\text{(1) 3-형식 [현실]}` -> `\text{(1) 3-form [Reality]}`
- `\text{(1) 센 타키온 작용 [현실]}` -> `\text{(1) Sen tachyon action [Reality]}`
- `\text{(1) 벽 전하 [VP 해석, 가정 H28]}` -> `\text{(1) Wall charge [VP Interpretation, Assumption H28]}`
- `\text{(5) [VP 확장, 가정 H3]}` -> `\text{(5) [VP Extension, Assumption H3]}`
- `\text{(6) 게이지 고정과 고스트 [현실] (` -> `\text{(6) Gauge fixing and ghosts [Reality] (`
- `\text{에서)}` -> `)}` (adjusting `\Theta_\Omega>0\text{에서)}` -> `\text{for }\Theta_\Omega>0)`)
- `\text{설정 번호}` -> `\text{Config ID}`
- `\text{지배}` -> `\text{Dom}`
- `\text{대치}` -> `\text{stalemate}`
- `\text{지배권 없음}` -> `\text{no authority}`
- `\text{상한 없음}` -> `\text{no upper bound}`
- `\text{(상한 없음, 감쇠 없음)}` -> `\text{(no upper bound, no decay)}`
- `\text{놓을 수 있는 세계}` -> `\text{placeable worlds}`
- `\text{활성 세계}` -> `\text{active worlds}`
- `\text{원시}` / `\text{정제}` -> `\text{prim}` / `\text{ref}`
- `\text{보손}` / `\text{페르미온}` -> `\text{boson}` / `\text{fermion}`
- `\text{정의되지 않음}` -> `\text{undefined}`
- `\text{비가역 과정 정지}` -> `\text{irreversible processes halted}`
- `\text{1비트 소거당}` -> `\text{per 1 bit erased}`
- `\text{원지정자의 부하}` -> `\text{load of the Prime Designator}`
- `\text{의 모드별 영점 에너지 크기}` -> `\text{ per-mode zero-point energy magnitudes}`
- `\text{정제 층 영역에서 }` -> `\text{in refined-layer domains: }`
- `\text{제논 영역}` -> `\text{Zeno regime}`
- `\text{(규모)}` -> `\text{(order of magnitude)}`
- `\text{시간 대칭 몫: }` -> `\text{time-symmetric part: }`
- `\text{복사장: }` -> `\text{radiation field: }`
- `\text{카이럴 극한의 }` -> `\text{in the chiral limit }`
- `\text{그 밖의 표준모형 장}` -> `\text{other SM fields}`
- `\text{보통 물질, ④를 기울일 때}` -> `\text{ordinary matter, when tilting ④}`
- `\text{끄는 비용은 VP 저장고 장부에 기록되고, 영역의 에너지-운동량에는 들어가지 않는다}` -> `\text{switch-off cost is recorded in the VP reservoir ledger and does not enter }T^{\Omega}_{\mu\nu}`
- `\text{영역 안의 어떤 관측으로도 }` -> `\text{no observation inside the domain yields }`
- `\text{에 대해 계산 가능하다}` -> `\text{ is computable relative to }` (rewrite `\mathfrak{A}\text{는 }\mathfrak{B}\text{에 대해 계산 가능하다}` -> `\mathfrak{A}\text{ is computable relative to }\mathfrak{B}`)
- `\text{해상도가 층의 바닥에 닿기 전: 원시 층, 또는 정제 층에서 }` -> `\text{before resolution hits the layer floor: primitive layer, or refined layer with }`
- `\text{유지 조건: }` / `\text{조건: }` -> `\text{holding condition: }` / `\text{condition: }`
- `\text{의 덩어리는 }` ... `\text{인 주체가 붙잡고 있다}` -> `\text{the bulk of }\Omega\text{ is held by an agent with }X_s=1`
- `\text{붙잡음이 걸리지 않음}` -> `\text{no holding required}`
- `\text{남음}` -> `\text{remains}`
- `\text{규모의 상쇄 오차}` -> `\text{-scale cancellation error}`
- `\text{RG 흐름}` -> `\text{RG flow}`
- `\text{은 늘지 않는다}` -> `\text{ does not increase}`
- `\text{모든 }` -> `\text{all }`
- `\text{에서}` -> `\text{ for }` / `\text{ at }` (context-appropriate natural English math phrasing)
- `\text{2차원 }` / `\text{4차원 }` / `\text{3차원 실제값 }` -> `\text{2D }` / `\text{4D }` / `\text{3D actual value }`
- `\text{-정리, 1986}` / `\text{-정리, 2011}` -> `\text{-theorem, 1986}` / `\text{-theorem, 2011}`
- `\text{(2-b) 유지}` -> `\text{(2-b) preserved}`
