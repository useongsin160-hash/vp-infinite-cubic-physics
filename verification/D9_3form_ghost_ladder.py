# -*- coding: utf-8 -*-
"""
VP 3단계 반영 확인 계산: D9 (9-P03, 3-형식 게이지장의 고스트의 고스트 사다리 세기)

기준 (VP 3단계 반영 대기 목록.md D9, 검증/09장/보고서.md 9-P03, 반영규칙.md 6절):
- D차원에서 무질량 반대칭 p-형식 게이지장 A_{mu_1 ... mu_p}는 가약 게이지 대칭을 가진다.
- 바탈린-빌코비스키(BV) / 타운젠드-시겔-오부호프 고스트 사다리 세기에서
  세대 k = 0, 1, ..., p마다 형식 차수 (p - k)인 장이 (k + 1)개 등장하고
  통계 부호는 (-1)^k이다(k=0: 원래 p-형식 1개 보손, k=1: (p-1)-형식 고스트·반고스트 2개 페르미온, ...).
- 일반 항등식 sum_{k=0}^p (-1)^k (k+1) C(D, p-k) = C(D-2, p)를 기호적으로 증명하고,
  D = 4에서 p = 1, 2, 3 각 항과 합계(p = 3이면 4 - 12 + 12 - 4 = 0)를 확인한다.

실행: python "반영/계산/D9_3형식_고스트_사다리.py"
"""
import sys
import sympy as sp

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass


def main():
    d_sym, x_sym = sp.symbols("D x")
    d_pos = sp.Symbol("D", integer=True, positive=True)

    print("=================================================================")
    print("VP 3단계 확인 계산 D9: p-형식 가약 게이지 대칭의 고스트 사다리 세기")
    print("=================================================================\n")

    print("[1] 일반 시공간 차원 D에 대한 기호 항등식 검증")
    print("    공식: sum_{k=0}^p (-1)^k * (k + 1) * C(D, p - k) = C(D - 2, p)")
    max_p = 5
    for p in range(max_p + 1):
        alt_sum = sum(((-1) ** k) * (k + 1) * sp.binomial(d_pos, p - k) for k in range(p + 1))
        expected = sp.binomial(d_pos - 2, p)
        diff = sp.simplify(sp.expand(alt_sum - expected))
        simplified = sp.simplify(sp.combsimp(alt_sum))
        print(f"  p = {p}: 합 = {simplified}, C(D-2, {p})와의 차 = {diff}")
        assert diff == 0

    # 생성함수 확인: (1 + x)^D * (1 + x)^(-2) = (1 + x)^(D - 2)
    gen_lhs = sp.series((1 + x_sym) ** d_sym * sum(((-1) ** k) * (k + 1) * x_sym ** k for k in range(max_p + 2)), x_sym, 0, max_p + 1)
    gen_rhs = sp.series((1 + x_sym) ** (d_sym - 2), x_sym, 0, max_p + 1)
    for p in range(max_p + 1):
        coeff_diff = sp.simplify(gen_lhs.coeff(x_sym, p) - gen_rhs.coeff(x_sym, p))
        assert coeff_diff == 0
    print(f"  생성함수 (1+x)^D / (1+x)^2 = (1+x)^(D-2) 전개 일치 확인 (차수 0..{max_p} 모두 차 = 0)\n")

    print("[2] D = 4 시공간에서 p = 1, 2, 3 고스트 사다리 명세\n")
    d_val = 4
    role_names = {
        (1, 0): "원래 1-형식 게이지장 A_mu",
        (1, 1): "0-형식 고스트·반고스트 (c, c_bar)",
        (2, 0): "원래 2-형식 게이지장 B_{mu nu}",
        (2, 1): "1-형식 고스트·반고스트",
        (2, 2): "0-형식 고스트의 고스트 (3개)",
        (3, 0): "원래 3-형식 게이지장 A_{nu rho sigma}",
        (3, 1): "2-형식 고스트·반고스트",
        (3, 2): "1-형식 고스트의 고스트",
        (3, 3): "0-형식 3차 고스트",
    }

    for p in (1, 2, 3):
        print(f"--- D = {d_val}, p = {p} ({p}-형식) ---")
        terms = []
        total = 0
        for k in range(p + 1):
            deg = p - k
            mult = k + 1
            sign = (-1) ** k
            comp = int(sp.binomial(d_val, deg))
            contrib = sign * mult * comp
            total += contrib
            terms.append(contrib)
            stat = "보손(+)" if sign > 0 else "페르미온(-)"
            desc = role_names[(p, k)]
            print(f"  k={k} | 차수 {deg}-형식 | 장 {mult}개 | {stat} | 성분 C(4,{deg})={comp} | 기여 = {contrib:+d} | {desc}")
        expr_str = " ".join(f"{terms[0]}" if i == 0 else (f"+ {t}" if t >= 0 else f"- {-t}") for i, t in enumerate(terms))
        expected_val = int(sp.binomial(d_val - 2, p))
        print(f"  합계: {expr_str} = {total} (C(4-2, {p}) = {expected_val})\n")
        assert total == expected_val

    print("[3] 3-형식(p = 3, D = 4) 게이지 매개변수 교차 확인")
    n_comp_3 = int(sp.binomial(4, 3))
    n_g0 = int(sp.binomial(4, 2))
    n_g1 = int(sp.binomial(4, 1))
    n_g2 = int(sp.binomial(4, 0))
    n_indep_gauge = n_g0 - n_g1 + n_g2
    n_off_shell_inv = n_comp_3 - n_indep_gauge
    print(f"  A_{{nu rho sigma}} 성분 수: C(4,3) = {n_comp_3}")
    print(f"  독립 게이지 자유도(포함-배제): C(4,2) - C(4,1) + C(4,0) = {n_g0} - {n_g1} + {n_g2} = {n_indep_gauge}")
    print(f"  게이지 불변 성분 수: {n_comp_3} - {n_indep_gauge} = {n_off_shell_inv} (장세기 F = E*sqrt(-g)*eps_4 자유도 1개)")
    print("  진공 운동 방정식 d*F = 0 (partial_mu E = 0)으로 공간에 퍼지는 파동 자유도는 0개다.")
    assert n_indep_gauge == 3 and n_off_shell_inv == 1

    print("\n결론 [D9 검증 완료]:")
    print("  4차원 3-형식(가정 H28)은 2-형식 고스트 2개, 1-형식 고스트 3개, 0-형식 고스트 4개의")
    print("  고스트의 고스트 사다리를 가지며, 성분 셈 4 - 12 + 12 - 4 = 0으로")
    print("  국소적으로 전파하는 자유도가 0이다. (6-f) 아래 9-P03 문안과 정확히 일치한다.")


if __name__ == "__main__":
    main()
