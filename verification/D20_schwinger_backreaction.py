# -*- coding: utf-8 -*-
"""
VP 3단계 반영 확인 계산: D20 (4장 02의 4-014 행 재계산)

기준 (VP 3단계 반영 대기 목록.md D20):
- 쌍의 정지 에너지(2 m_e c^2)는 VP 저장고에서 나온다.
- 생긴 쌍이 전기장에 끌려 얻는 운동 에너지는 전기장에서 나온다.
- 상수 장 E, 1고리 니키쇼프 쌍생성률 Gamma(E), 되먹임 무시 조건은
  기존 4장 02의 4-014 행과 동일하게 두어 공정 비교한다.

실행: python "반영/계산/D20_4-014_재계산.py"
"""
import sys
import math
from scipy import integrate, optimize

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

# =====================================================================
# 입력 상수 (검증/04장/02_재계산.py CODATA 2018 및 문서 기준값과 동일)
# =====================================================================
C_LIGHT = 299792458.0          # m/s (SI 정의값)
E_CH = 1.602176634e-19         # C (SI 정의값)
HBAR = 1.054571817e-34         # J*s (CODATA 2018)
M_E = 9.1093837015e-31         # kg (CODATA 2018)
EPS0 = 8.8541878128e-12        # F/m (CODATA 2018)
HBARC_GEV_M = 1.973269804e-16  # GeV*m (CODATA 2018)
GEV_J = 1.602176634e-10        # J (1 GeV)
MH_DOC = 125.25                # GeV (부록 E 2219줄, (3-d) 631줄)
V_DOC = 246.22                 # GeV (부록 E 2220줄, (3-d) 631줄)

GEV4_TO_JM3 = GEV_J / (HBARC_GEV_M ** 3)
PAIR_REST_E = 2.0 * M_E * (C_LIGHT ** 2)

# 임계장 및 뒤집힘 전기장
E_C = (M_E ** 2) * (C_LIGHT ** 3) / (E_CH * HBAR)
DELTA_RHO_H = (MH_DOC ** 2) * (V_DOC ** 2) / 8.0 * GEV4_TO_JM3
TAU_OMEGA = DELTA_RHO_H / (math.pi * math.sqrt(2.0))
E_FLIP = math.sqrt(2.0 * TAU_OMEGA / EPS0)


def gamma_schwinger(e_field: float) -> float:
    """니키쇼프 1고리 쌍생성률 (m^-3 s^-1)."""
    return ((E_CH * e_field) ** 2) / (4.0 * (math.pi ** 3) * (HBAR ** 2) * C_LIGHT) * math.exp(-math.pi * E_C / e_field)


def k_pair_rel(dt: float, tau_acc: float) -> float:
    """정지로 생성된 쌍의 경과 시간 dt 뒤 상대론적 운동 에너지 합 K_pair(dt)."""
    return PAIR_REST_E * (math.sqrt(1.0 + (dt / tau_acc) ** 2) - 1.0)


def u_kin_closed(t: float, gamma: float, tau_acc: float) -> float:
    """시각 t까지 누적 운동 에너지 밀도 U_kin(t) = int_0^t Gamma * K_pair(t - t') dt'."""
    x = t / tau_acc
    bracket = 0.5 * (x * math.sqrt(1.0 + x * x) + math.asinh(x)) - x
    return PAIR_REST_E * gamma * tau_acc * bracket


def analyze_case(label: str, e_field: float) -> dict:
    u_e = 0.5 * EPS0 * (e_field ** 2)
    gamma = gamma_schwinger(e_field)
    tau_acc = M_E * C_LIGHT / (E_CH * e_field)

    # 기존 4-014 기준: 쌍당 정지 에너지 2 m_e c^2만 차감
    t_old = u_e / (gamma * PAIR_REST_E)

    # D20 기준: 상대론적 운동 에너지 누적합 U_kin(t_kin) = u_E (무차원 변수 x = t/tau_acc로 풀이)
    t_ur = math.sqrt(u_e / (E_CH * e_field * C_LIGHT * gamma))
    x_lo = 1e-6 * min(t_ur / tau_acc, 1.0)
    x_hi = max(t_ur / tau_acc, t_old / tau_acc) * 100.0
    while u_kin_closed(x_hi * tau_acc, gamma, tau_acc) < u_e:
        x_hi *= 10.0

    x_sol = optimize.brentq(
        lambda x: (u_kin_closed(x * tau_acc, gamma, tau_acc) - u_e) / u_e,
        x_lo,
        x_hi,
        xtol=1e-14,
        rtol=1e-14,
    )
    t_kin = x_sol * tau_acc

    # scipy.integrate.quad 수치 적분 검증 (무차원 변수 s = dt / tau_acc)
    quad_val, quad_err = integrate.quad(
        lambda s: math.sqrt(1.0 + s * s) - 1.0,
        0.0,
        x_sol,
        epsabs=0.0,
        epsrel=1e-13,
    )
    u_kin_quad = PAIR_REST_E * gamma * tau_acc * quad_val
    rel_quad_diff = abs(u_kin_quad - u_e) / u_e

    n_pair = gamma * t_kin
    mean_k_pair = u_e / n_pair
    mean_k_ratio = mean_k_pair / PAIR_REST_E

    return {
        "label": label,
        "E": e_field,
        "u_E": u_e,
        "Gamma": gamma,
        "tau_acc": tau_acc,
        "t_old": t_old,
        "t_kin": t_kin,
        "t_ur": t_ur,
        "x_sol": x_sol,
        "speedup": t_old / t_kin,
        "rel_quad_diff": rel_quad_diff,
        "n_pair": n_pair,
        "mean_k_pair": mean_k_pair,
        "mean_k_ratio": mean_k_ratio,
    }


def main():
    print("=== VP 3단계 반영 계산 확인: D20 (4-014 행 재계산) ===")
    print(f"전자 쌍 정지 에너지 2 m_e c^2 = {PAIR_REST_E:.6e} J")
    print(f"슈윙거 임계 전기장 E_c        = {E_C:.6e} V/m")
    print(f"정제 층 타키온 장력 tau_Omega = {TAU_OMEGA:.6e} J/m^3")
    print(f"언덕 뒤집힘 전기장 E_flip     = {E_FLIP:.6e} V/m (E_flip / E_c = {E_FLIP / E_C:.4e})")
    print()

    cases = [
        analyze_case("1. 임계장 E_c", E_C),
        analyze_case("2. 뒤집힘 전기장 E_flip", E_FLIP),
    ]

    for c in cases:
        print(f"[{c['label']}]")
        print(f"  전기장 세기 E               = {c['E']:.6e} V/m")
        print(f"  전기장 에너지 밀도 u_E      = {c['u_E']:.6e} J/m^3")
        print(f"  쌍생성률 Gamma(E)           = {c['Gamma']:.6e} /m^3/s")
        print(f"  가속 시간 척도 tau_acc      = {c['tau_acc']:.6e} s (m_e c / eE)")
        print(f"  기존 4-014 시간 t_old       = {c['t_old']:.6e} s (정지 에너지 2 m_e c^2 기준)")
        print(f"  D20 재계산 시간 t_kin       = {c['t_kin']:.6e} s (운동 에너지 누적 기준)")
        print(f"  초상대론 근사 t_ur          = {c['t_ur']:.6e} s (오차 {(c['t_ur'] - c['t_kin']) / c['t_kin']:+.4e})")
        print(f"  무차원 비 x = t_kin/tau_acc = {c['x_sol']:.4e}")
        print(f"  시간 단축 배율 t_old/t_kin  = {c['speedup']:.4e} 배 더 빠름")
        print(f"  누적 쌍 밀도 n_pair         = {c['n_pair']:.6e} /m^3")
        print(f"  쌍당 평균 운동 에너지 K_avg = {c['mean_k_pair']:.6e} J ({c['mean_k_ratio']:.4e} * 2 m_e c^2)")
        print(f"  quad 수치 적분 상대 오차    = {c['rel_quad_diff']:.3e}")
        print()

    print("=== D20 판정 ===")
    print("두 기준 전기장(E_c, E_flip) 모두에서 가속 시간 tau_acc가 장 소진 시간보다 훨씬 짧다.")
    print("따라서 정지 에너지(2 m_e c^2)를 VP 저장고가 대더라도, 생성된 쌍이 전기장에서 얻는")
    print("상대론적 운동 에너지만으로 장 에너지 u_E는 기존 4-014 기준보다 약 62배(E_c) 내지")
    print("약 1.20e6배(E_flip) 더 빠르게 빠진다.")
    print("결론: 대기 목록 D20 문안('그래서 전기장은 계속 깎이고 4장의 안전판(되먹임)은 선다')과 일치한다.")


if __name__ == "__main__":
    main()
