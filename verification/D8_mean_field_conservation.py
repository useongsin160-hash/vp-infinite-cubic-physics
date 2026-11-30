# -*- coding: utf-8 -*-
"""
VP 3단계 반영 확인 계산: D8 (9장 평균장 규칙에서 다체 엔트로피·점유수·상관 보존)

기준 (VP 3단계 반영 대기 목록.md D8, 반영규칙.md 6절):
- H27은 입자 수 보존 TDHF만 쓴다.
- 영역에 편입된 다체 상태는 그대로 지니고, 운동을 만드는 생성자만
  평균장 h_HF[rho_hat]의 한 입자 연산자 합 H_1 = sum h_ij c_i^dag c_j로 바꾼다.
- 한 입자 유니터리 발전에서 다음이 모두 보존되는지 확인한다:
  (1) 다체 폰 노이만 엔트로피 S_N = -Tr(rho_N ln rho_N) 및 rho_N 스펙트럼
  (2) 한 입자 밀도 행렬 규격 Tr(rho_hat) = N, 고유값(점유수), 페르미온 엔트로피 S_1
  (3) 1-RDM 발전과 TDHF 식 일치: rho_hat(t) = u(t) rho_hat(0) u(t)^dag
  (4) 상관 엔트로피 I_corr = S_1 - S_N 및 2체 상관 누적량 ||lambda_2||_F (새 상관 생성 0)
  (5) N 중첩 상태의 짝 맺음 텐서 kappa 특이값 (들고 들어온 채 얾, 새로 안 생김)
  (6) 대조군: 같은 슬레이터 초기 상태에 참 2체 상호작용(delta_S = 1)을 켜면
      점유수와 2체 누적량이 달라짐을 확인.

실행: python "반영/계산/D8_평균장_보존.py"
"""
import sys
import numpy as np
import scipy.linalg as la

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass


def build_fock_operators(n_modes: int):
    """조르당-위그너 부호 규칙으로 M모드 포크 공간(2^M차원)의 c_i, c_i^dag 구성."""
    dim = 1 << n_modes
    c_ops = []
    for i in range(n_modes):
        c = np.zeros((dim, dim), dtype=complex)
        for state in range(dim):
            if (state >> i) & 1:
                parity = bin(state & ((1 << i) - 1)).count("1")
                sign = -1.0 if (parity & 1) else 1.0
                c[state ^ (1 << i), state] = sign
        c_ops.append(c)
    cdag_ops = [c.conj().T for c in c_ops]
    return c_ops, cdag_ops


def get_1rdm(rho_n: np.ndarray, c_ops, cdag_ops) -> np.ndarray:
    """한 입자 축약 밀도 행렬 rho1_{ij} = Tr(rho_N c_j^dag c_i), 규격 Tr(rho1) = N."""
    m = len(c_ops)
    rho1 = np.zeros((m, m), dtype=complex)
    for i in range(m):
        for j in range(m):
            rho1[i, j] = np.trace(rho_n @ cdag_ops[j] @ c_ops[i])
    return 0.5 * (rho1 + rho1.conj().T)


def get_2rdm_cumulant(rho_n: np.ndarray, rho1: np.ndarray, c_ops, cdag_ops) -> np.ndarray:
    """2체 상관 누적량 lambda2_{ijkl} = <c_k^dag c_l^dag c_j c_i> - (rho1_{ik} rho1_{jl} - rho1_{il} rho1_{jk})."""
    m = len(c_ops)
    lam = np.zeros((m, m, m, m), dtype=complex)
    for i in range(m):
        for j in range(m):
            for k in range(m):
                for l in range(m):
                    g2 = np.trace(rho_n @ cdag_ops[k] @ cdag_ops[l] @ c_ops[j] @ c_ops[i])
                    lam[i, j, k, l] = g2 - (rho1[i, k] * rho1[j, l] - rho1[i, l] * rho1[j, k])
    return lam


def get_kappa(rho_n: np.ndarray, c_ops) -> np.ndarray:
    """이상 짝 맺음 텐서 kappa_{ij} = Tr(rho_N c_j c_i)."""
    m = len(c_ops)
    kap = np.zeros((m, m), dtype=complex)
    for i in range(m):
        for j in range(m):
            kap[i, j] = np.trace(rho_n @ c_ops[j] @ c_ops[i])
    return kap


def vn_entropy(mat: np.ndarray) -> float:
    """폰 노이만 엔트로피 -Tr(mat ln mat)."""
    ev = np.linalg.eigvalsh(0.5 * (mat + mat.conj().T))
    ev = ev[ev > 1e-15]
    return float(-np.sum(ev * np.log(ev)))


def fermi_1body_entropy(rho1: np.ndarray) -> float:
    """페르미온 한 입자 엔트로피 -Tr[rho1 ln rho1 + (I - rho1) ln(I - rho1)]."""
    ev = np.linalg.eigvalsh(0.5 * (rho1 + rho1.conj().T))
    s = 0.0
    for n in ev:
        if n > 1e-15:
            s -= float(n * np.log(n))
        if 1.0 - n > 1e-15:
            s -= float((1.0 - n) * np.log(1.0 - n))
    return s


def lift_one_body(h1: np.ndarray, c_ops, cdag_ops) -> np.ndarray:
    """한 입자 에르미트 행렬 h1을 2차 양자화 다체 연산자 H_1 = sum h_{ij} c_i^dag c_j로 올림."""
    m = len(c_ops)
    dim = c_ops[0].shape[0]
    h_many = np.zeros((dim, dim), dtype=complex)
    for i in range(m):
        for j in range(m):
            h_many += h1[i, j] * (cdag_ops[i] @ c_ops[j])
    return 0.5 * (h_many + h_many.conj().T)


def evolve_d8_tdhf(rho_n0: np.ndarray, h0: np.ndarray, v_int: np.ndarray,
                   c_ops, cdag_ops, dt: float, steps: int):
    """자기일관 h_HF[rho1(t)] 한 입자 유니터리로 다체 rho_N과 1체 TDHF rho1을 함께 발전."""
    m = h0.shape[0]

    def h_hf(rho1: np.ndarray) -> np.ndarray:
        vhf = np.einsum("ijkl,lj->ik", v_int, rho1)
        mat = h0 + vhf
        return 0.5 * (mat + mat.conj().T)

    rho_n = rho_n0.copy()
    rho1_tdhf = get_1rdm(rho_n0, c_ops, cdag_ops)
    u_tot = np.eye(m, dtype=complex)

    for _ in range(steps):
        h_start = h_hf(rho1_tdhf)
        u_half = la.expm(-0.5j * dt * h_start)
        rho1_mid = u_half @ rho1_tdhf @ u_half.conj().T
        h_mid = h_hf(rho1_mid)
        u_step = la.expm(-1.0j * dt * h_mid)
        u_tot = u_step @ u_tot
        rho1_tdhf = u_step @ rho1_tdhf @ u_step.conj().T

        h1_many = lift_one_body(h_mid, c_ops, cdag_ops)
        u_many = la.expm(-1.0j * dt * h1_many)
        rho_n = u_many @ rho_n @ u_many.conj().T

    rho_n = 0.5 * (rho_n + rho_n.conj().T)
    return rho_n, rho1_tdhf, u_tot


def main():
    n_modes = 4
    c_ops, cdag_ops = build_fock_operators(n_modes)
    dim = 1 << n_modes
    rng = np.random.default_rng(20261130)

    # 무작위 에르미트 1체 해밀토니언 H0 및 반대칭 2체 상호작용 V_ijkl
    h0_raw = rng.standard_normal((n_modes, n_modes)) + 1j * rng.standard_normal((n_modes, n_modes))
    h0 = 0.5 * (h0_raw + h0_raw.conj().T)

    v_raw = rng.standard_normal((n_modes, n_modes, n_modes, n_modes)) + 1j * rng.standard_normal((n_modes, n_modes, n_modes, n_modes))
    v_as = 0.25 * (v_raw - v_raw.transpose(1, 0, 2, 3) - v_raw.transpose(0, 1, 3, 2) + v_raw.transpose(1, 0, 3, 2))
    v_int = 0.5 * (v_as + v_as.transpose(2, 3, 0, 1).conj())

    dt = 0.05
    steps = 100
    tol = 1e-12

    print("=================================================================")
    print("VP 3단계 확인 계산 D8: 9장 평균장 규칙 (한 입자 유니터리 보존 검증)")
    print(f"모드 수 M = {n_modes}, 포크 공간 차원 = {dim}, 시간 간격 dt = {dt}, 스텝 = {steps}")
    print("=================================================================\n")

    # -----------------------------------------------------------------
    # 사례 1: 상관된 혼합 2입자 다체 상태 (슬레이터 행렬식이 아닌 상태)
    # -----------------------------------------------------------------
    n2_idx = [s for s in range(dim) if bin(s).count("1") == 2]
    a_mat = rng.standard_normal((len(n2_idx), len(n2_idx))) + 1j * rng.standard_normal((len(n2_idx), len(n2_idx)))
    rho_sub = a_mat @ a_mat.conj().T
    rho_sub /= np.trace(rho_sub)
    rho_n0 = np.zeros((dim, dim), dtype=complex)
    for a, ia in enumerate(n2_idx):
        for b, ib in enumerate(n2_idx):
            rho_n0[ia, ib] = rho_sub[a, b]

    rho1_0 = get_1rdm(rho_n0, c_ops, cdag_ops)
    lam_0 = get_2rdm_cumulant(rho_n0, rho1_0, c_ops, cdag_ops)
    kap_0 = get_kappa(rho_n0, c_ops)
    sn_0 = vn_entropy(rho_n0)
    s1_0 = fermi_1body_entropy(rho1_0)
    str_0 = vn_entropy(rho1_0)
    ev_n0 = np.linalg.eigvalsh(0.5 * (rho_n0 + rho_n0.conj().T))
    ev_10 = np.linalg.eigvalsh(rho1_0)

    rho_nf, rho1_tdhf, u_tot = evolve_d8_tdhf(rho_n0, h0, v_int, c_ops, cdag_ops, dt, steps)
    rho1_f = get_1rdm(rho_nf, c_ops, cdag_ops)
    lam_f = get_2rdm_cumulant(rho_nf, rho1_f, c_ops, cdag_ops)
    kap_f = get_kappa(rho_nf, c_ops)
    sn_f = vn_entropy(rho_nf)
    s1_f = fermi_1body_entropy(rho1_f)
    str_f = vn_entropy(rho1_f)
    ev_nf = np.linalg.eigvalsh(rho_nf)
    ev_1f = np.linalg.eigvalsh(rho1_f)

    diff_tr = abs(np.trace(rho1_f).real - np.trace(rho1_0).real)
    diff_tdhf = float(np.max(np.abs(rho1_f - rho1_tdhf)))
    diff_u = float(np.max(np.abs(rho1_f - u_tot @ rho1_0 @ u_tot.conj().T)))
    diff_sn = abs(sn_f - sn_0)
    diff_s1 = abs(s1_f - s1_0)
    diff_str = abs(str_f - str_0)
    diff_ev_n = float(np.max(np.abs(ev_nf - ev_n0)))
    diff_ev_1 = float(np.max(np.abs(ev_1f - ev_10)))
    diff_icorr = abs((s1_f - sn_f) - (s1_0 - sn_0))
    lam0_norm = float(np.linalg.norm(lam_0))
    lamf_norm = float(np.linalg.norm(lam_f))
    diff_lam = abs(lamf_norm - lam0_norm)
    kap0_norm = float(np.linalg.norm(kap_0))
    kapf_norm = float(np.linalg.norm(kap_f))

    print("[사례 1] 상관된 혼합 N=2 다체 상태 (H27 한 입자 유니터리 발전)")
    print(f"  Tr(rho_hat)             : 초기 = {np.trace(rho1_0).real:.12f}, 나중 = {np.trace(rho1_f).real:.12f}, |차| = {diff_tr:.3e}")
    print(f"  1-RDM 대 TDHF u*rho1*u+ : max |rho1(T) - rho1_TDHF| = {diff_tdhf:.3e}, max |rho1(T) - u rho1(0) u+| = {diff_u:.3e}")
    print(f"  다체 엔트로피 S_N       : 초기 = {sn_0:.12f}, 나중 = {sn_f:.12f}, |차| = {diff_sn:.3e}")
    print(f"  페르미 1체 엔트로피 S_1 : 초기 = {s1_0:.12f}, 나중 = {s1_f:.12f}, |차| = {diff_s1:.3e}")
    print(f"  1체 -Tr(rho_hat ln rho) : 초기 = {str_0:.12f}, 나중 = {str_f:.12f}, |차| = {diff_str:.3e}")
    print(f"  상관 엔트로피 (S_1-S_N) : 초기 = {s1_0-sn_0:.12f}, 나중 = {s1_f-sn_f:.12f}, |차| = {diff_icorr:.3e}")
    print(f"  rho_N 고유값 최대 차    : {diff_ev_n:.3e}")
    print(f"  rho_hat 고유값(점유수)차: {diff_ev_1:.3e}")
    print(f"  2체 상관 누적량 ||lam2||: 초기 = {lam0_norm:.12f}, 나중 = {lamf_norm:.12f}, |차| = {diff_lam:.3e}")
    print(f"  짝 맺음 ||kappa||_F     : 초기 = {kap0_norm:.3e}, 나중 = {kapf_norm:.3e}\n")

    assert diff_tr < tol and diff_tdhf < tol and diff_u < tol
    assert diff_sn < tol and diff_s1 < tol and diff_str < tol and diff_icorr < tol
    assert diff_ev_n < tol and diff_ev_1 < tol and diff_lam < tol
    assert lam0_norm > 0.1 and kapf_norm < tol

    # -----------------------------------------------------------------
    # 사례 2: 비상관 슬레이터 행렬식 (N=2, kappa=0, lambda2=0)
    # -----------------------------------------------------------------
    vac = np.zeros(dim, dtype=complex)
    vac[0] = 1.0
    psi_sd = cdag_ops[0] @ cdag_ops[1] @ vac
    rho_sd0 = np.outer(psi_sd, psi_sd.conj())
    rho_sdf, rho1_sd_tdhf, _ = evolve_d8_tdhf(rho_sd0, h0, v_int, c_ops, cdag_ops, dt, steps)
    rho1_sdf = get_1rdm(rho_sdf, c_ops, cdag_ops)
    lam_sd0 = float(np.linalg.norm(get_2rdm_cumulant(rho_sd0, get_1rdm(rho_sd0, c_ops, cdag_ops), c_ops, cdag_ops)))
    lam_sdf = float(np.linalg.norm(get_2rdm_cumulant(rho_sdf, rho1_sdf, c_ops, cdag_ops)))
    s1_sdf = fermi_1body_entropy(rho1_sdf)
    sn_sdf = vn_entropy(rho_sdf)

    print("[사례 2] 비상관 N=2 슬레이터 행렬식 (H27 발전 뒤에도 비상관 유지)")
    print(f"  ||lambda2||_F : 초기 = {lam_sd0:.3e}, 나중 = {lam_sdf:.3e}")
    print(f"  S_N, S_1      : 나중 S_N = {sn_sdf:.3e}, 나중 S_1 = {s1_sdf:.3e}\n")

    assert lam_sd0 < tol and lam_sdf < tol and s1_sdf < tol and sn_sdf < tol

    # -----------------------------------------------------------------
    # 사례 3: BCS 짝 맺은 N 중첩 상태 (들고 들어온 짝 맺음은 얼고 유지)
    # -----------------------------------------------------------------
    psi_bcs = (
        vac
        + 0.6 * (cdag_ops[0] @ cdag_ops[1] @ vac)
        + 0.5 * (cdag_ops[2] @ cdag_ops[3] @ vac)
        + 0.3 * (cdag_ops[0] @ cdag_ops[1] @ cdag_ops[2] @ cdag_ops[3] @ vac)
    )
    psi_bcs /= np.linalg.norm(psi_bcs)
    rho_bcs0 = np.outer(psi_bcs, psi_bcs.conj())
    kap_b0 = get_kappa(rho_bcs0, c_ops)
    sv_b0 = np.linalg.svd(kap_b0, compute_uv=False)

    rho_bcsf, _, u_b = evolve_d8_tdhf(rho_bcs0, h0, v_int, c_ops, cdag_ops, dt, steps)
    kap_bf = get_kappa(rho_bcsf, c_ops)
    sv_bf = np.linalg.svd(kap_bf, compute_uv=False)
    diff_kap_law = float(np.max(np.abs(kap_bf - u_b @ kap_b0 @ u_b.T)))
    diff_kap_sv = float(np.max(np.abs(sv_bf - sv_b0)))

    print("[사례 3] BCS 짝 맺은 N 중첩 상태 (입자 수 보존 H27 아래)")
    print(f"  ||kappa||_F            : 초기 = {np.linalg.norm(kap_b0):.12f}, 나중 = {np.linalg.norm(kap_bf):.12f}")
    print(f"  kappa(T) = u kap(0) u^T: max diff = {diff_kap_law:.3e}")
    print(f"  짝 텐서 특이값 최대 차 : {diff_kap_sv:.3e}\n")

    assert diff_kap_law < tol and diff_kap_sv < tol and np.linalg.norm(kap_b0) > 0.1

    # -----------------------------------------------------------------
    # 사례 4: 대조군 (delta_S = 1, 참 2체 상호작용 포함 정확한 다체 발전)
    # -----------------------------------------------------------------
    h_full = lift_one_body(h0, c_ops, cdag_ops)
    h2_part = np.zeros((dim, dim), dtype=complex)
    for i in range(n_modes):
        for j in range(n_modes):
            for k in range(n_modes):
                for l in range(n_modes):
                    if abs(v_int[i, j, k, l]) > 1e-15:
                        h2_part += 0.25 * v_int[i, j, k, l] * (cdag_ops[i] @ cdag_ops[j] @ c_ops[l] @ c_ops[k])
    h_full = 0.5 * (h_full + h2_part + (h_full + h2_part).conj().T)
    u_exact = la.expm(-1.0j * (dt * steps) * h_full)
    rho_exact = u_exact @ rho_sd0 @ u_exact.conj().T
    rho1_exact = get_1rdm(rho_exact, c_ops, cdag_ops)
    lam_exact = float(np.linalg.norm(get_2rdm_cumulant(rho_exact, rho1_exact, c_ops, cdag_ops)))
    s1_exact = fermi_1body_entropy(rho1_exact)
    ev1_exact = np.linalg.eigvalsh(rho1_exact)

    print("[사례 4] 대조군: 같은 슬레이터 초기 상태의 참 2체 다체 발전 (delta_S = 1 모형)")
    print(f"  ||lambda2||_F      : {lam_exact:.12f} (> 0, 상관이 새로 생성됨)")
    print(f"  페르미 1체 엔트로피: {s1_exact:.12f} (> 0, 점유수가 0과 1에서 벗어남)")
    print(f"  자연 궤도 점유수   : {[round(float(x), 8) for x in ev1_exact]}\n")

    assert lam_exact > 0.1 and s1_exact > 0.1

    print("결론 [D8 검증 완료]:")
    print("  한 입자 유니터리 H_1 = sum h_ij(t) c_i^dag c_j 발전은")
    print("  (1) 다체 엔트로피 S_N과 한 입자 점유수(S_1 포함)를 정밀하게 보존하고,")
    print("  (2) 상관을 새로 만들지 않으며(||lambda2||_F 보존),")
    print("  (3) 들고 들어온 짝 맺은 상관은 유지하되 0에서 새로 만들지 않는다.")
    print("  대기 목록 5절 D8 문안과 완전히 일치한다.")


if __name__ == "__main__":
    main()
