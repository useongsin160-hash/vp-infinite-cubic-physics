# VP 무량 입방 물리학 (순수판) 판 2.0

*[English](README.md) | 한국어*

> 가상 입자가 실재한다는 전제 위에 세운 가상 물리·수학 체계의 독립 문서입니다. Claude Pro 구독 한도 안에서 적대적 멀티 에이전트 동료 검토 파이프라인으로 전 장을 검증하고 판 2.0(한국어·영문)으로 완성했습니다.

- **본문 읽기 (판 2.0)**: [영문 완성본 (3,359줄)](docs/VP-Infinite-Cubic-Physics-v2.0-EN.md) | [한국어 완성본 (3,359줄)](docs/VP-Infinite-Cubic-Physics-v2.0-KO.md)
- **영문 용어집**: [docs/glossary-en-ko.md](docs/glossary-en-ko.md)
- **검증·반영 규칙 및 기록**: [workflow/CLAUDE.md](workflow/CLAUDE.md) | [workflow/stage3-rules.ko.md](workflow/stage3-rules.ko.md) | [workflow/final-qa-report.ko.md](workflow/final-qa-report.ko.md)

## 핵심 검증 결과 요약

- **Claude Code 사용량 (2026-11-13 ~ 11-30, Pro 플랜)**: 서브에이전트 `123`개, API 호출 `3,462`회, 총 `764,502,861` 토큰(출력 `1,103만` 토큰, 프롬프트 캐시 읽기 비율 **`94.4%`**)
- **적대적 동료 검토 성과**: 12개 장 보고서, 확정 지적 `257`건(반박 에이전트가 오탐 후보 `4-F27` 기각), 설계 결정 `47`건(`D0`~`D46`), 새 가정 `7`건(`H28`~`H34`)
- **판 1.9 → 2.0 무결성 감사**: 전체 `334`개 diff 덩어리 ↔ `582`행 반영 기록 1:1 매칭(누락 `0`건, 유령 반영 `0`건, 줄표 `0`개, 부록 G Lean 4 선언 `68`개 바이트 보존)

## 파이썬 확인 계산 재현

```bash
pip install numpy scipy sympy
python verification/D8_mean_field_conservation.py
python verification/D9_3form_ghost_ladder.py
python verification/D20_schwinger_backreaction.py
```

- `D8`: 16차원 페르미온 포크 공간 TDHF 한 입자 유니터리 보존 (`|차| < 5 × 10⁻¹⁵`)
- `D9`: 4차원 3-형식 고스트의 고스트 사다리 (`4 − 12 + 12 − 4 = 0`, 전파 자유도 `0`)
- `D20`: 슈윙거 쌍생성 상대론적 운동 에너지 소진 시간 (`E_c` 62.1배, `E_flip` 1.20 × 10⁶배 단축)

## 라이선스

- 문서(`docs/`, `workflow/`, `reports/`): **CC BY 4.0**
- 파이썬 검증 스크립트(`verification/*.py`): **MIT License**
