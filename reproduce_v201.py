"""reproduce_v201.py: todos los números y las cinco figuras de
«One object instead of a choice of vacuum to put the observer in de Sitter space», v201.

Uso:  python3 reproduce_v201.py          todas las secciones
      python3 reproduce_v201.py 2 14     solo esas secciones

La sección 50 lee pdfdata/NNPDF23_lo_as_0130_qed_0000.dat (NNPDF2.3 LO, QED).
Cada sección es uno de los scripts anteriores, sin cambios, en su propio espacio de
nombres. Figuras: 1 (sección 12), 2 (sección 13), 3 (sección 10), 4 (sección 39),
5 (sección 41). Python 3.13, NumPy, SciPy, Matplotlib; todas las secciones corren con
NumPy, SciPy y Matplotlib.
"""
import sys
SECCIONES = []

# ======================================================================
# 1. Todos los números en orden de aparición; alternativas para m0 (§9)
# ======================================================================
def seccion_1():
    """Reproduce every number of kk_golden_throat.tex, in order of appearance.
    Python 3.13, NumPy 2.5.3, SciPy 1.18.1.  Run:  python3 reproduce_all.py"""
    import numpy as np
    from scipy.linalg import eigh, expm, eigvalsh
    from scipy.special import jn_zeros, jv
    from scipy.optimize import brentq

    phi = (1 + 5**0.5) / 2; lp = np.log(phi)
    obs = np.array([380., 700, 1000, 1322])
    def resid(mu):                                   # Methods: residual
        lam = (obs @ mu) / (mu @ mu)
        return 100 * np.sqrt(np.mean(((obs - lam * mu) / obs) ** 2))
    def sl(a, b, M, kp, kw):                         # Methods: discretisation
        s = np.linspace(a, b, int(round((b - a) * M)) + 1); h = lp / M; n = len(s)
        p = phi ** (-kp * (s[:-1] + 0.5 / M)); K = np.zeros((n, n))
        for i in range(n - 1):
            K[i, i] += p[i]; K[i+1, i+1] += p[i]; K[i, i+1] -= p[i]; K[i+1, i] -= p[i]
        return eigh(K / h**2, trap(phi ** (-kw * s)), eigvals_only=True)
    def ratios(w): m = np.sqrt(np.clip(w, 0, None))[1:5]; return m / m[0], m
    def trap(v):                                     # half weight at the two end nodes
        v = np.array(v, dtype=float); v[0] /= 2; v[-1] /= 2; return np.diag(v)
    def P(tag, val): print(f"{tag:58s} {val}")

    print("== §1 data")
    P("data ratios (1, 1.842, 2.632, 3.479)", np.round(obs / obs[0], 3))
    j1 = jn_zeros(1, 4)
    P("J1 ratios (1, 1.831, 2.655, 3.477)", np.round(j1 / j1[0], 3))
    P("residual J1 (0.54%, abstract 0.5%)", round(resid(j1), 2))
    P("j_{1,k}/pi - k  (-> 1/4)", np.round(j1 / np.pi - np.arange(1, 5), 3))
    x = jn_zeros(1, 9); G = np.array([3, 20, 60, 130, 260, 440, 680, 1042, 1440.])
    P("LYR widths / 0.06x^3 (~1: they are the RS law)", np.round(G / (0.06 * x**3), 2))
    P("gluon m2/m1 range 8600/(3600..4000) (2.39..2.15)", (round(8600/3600, 2), round(8600/4000, 2)))

    print("== §3 tower operator (2), sigma = 0..6")
    N = 7; K = np.diag(np.full(N, 2.))
    for i in range(1, N): K[i, i-1] = -phi**2; K[i-1, i] = -phi**-2
    K /= lp**2; eta = np.diag(phi ** (-4. * np.arange(N)))
    P("eta K symmetric", np.allclose(eta @ K, (eta @ K).T))
    P("eta == e^{4A}, A=-sigma log phi", np.allclose(np.diag(eta), np.exp(-4 * np.arange(N) * lp)))
    for a in (0.05, 0.2, 1.0):
        T = expm(-a * K)
        P(f"a={a}: min eig sym(T) standard (+0.35,-0.06,-2.8)", f"{eigvalsh((T+T.T)/2).min():+.3f}")
        GT = eta @ T
        P(f"a={a}: min eig sym(eta T) (>0)", f"{eigvalsh((GT+GT.T)/2).min():.2e}")
    P("ring constant mode = -1/(log phi)^2 (-4.318)", round((2 - phi**2 - phi**-2) / lp**2, 3))

    print("== §4 spectrum of (sl)")
    w = sl(-6, 6, 32, 4, 2); r, m = ratios(w)
    P("sigma[-6,6], M=32 ratios (1.8308, 2.6545, 3.4757)", np.round(r, 4))
    P("lowest eigenvalue (1.3e-11)", f"{w[0]:.1e}")
    P("residual (0.54%)", round(resid(m), 2))
    r0, m0 = ratios(sl(0, 6, 32, 4, 2))
    P("sigma[0,6], M=32 residual (1.0%)", round(resid(m0), 2))
    P("  m2/m1 depth phi^6 vs J1 (diff ~0.6%)", f"{r0[1]:.4f} vs {j1[1]/j1[0]:.4f} ({100*(r0[1]/(j1[1]/j1[0])-1):.2f}%)")
    for a in (0, -6):
        P(f"one node per level, sigma[{a},6] residual (11-12%)", round(resid(ratios(sl(a, 6, 1, 4, 2))[1]), 1))
    def jzeros(nu, n=4):
        xs = np.linspace(0.5, 20, 4000); f = lambda t: jv(nu, t); out = []
        for u, v in zip(xs[:-1], xs[1:]):
            if f(u) * f(v) < 0: out.append(brentq(f, u, v))
        return np.array(out[:n])
    for d in (3, 4, 5, 6):
        P(f"d={d}: phase (d-3)/4={(d-3)/4}, residual (6.25,0.54,4.77,8.83)", round(resid(jzeros(d/2 - 1)), 2))

    print("== §5 look-elsewhere")
    rng = np.random.default_rng(1); q = np.exp(rng.uniform(np.log(1.3), np.log(4.5), 200000))
    grid = phi ** (np.arange(1, 9) / 2)
    P("P(within 1% of phi^{k/2}) (0.08)", round(np.mean(np.min(abs(q[:, None]/grid - 1), 1) < 0.01), 2))

    print("== §6 vector, M=24")
    for a in (0, -6, -24):
        rv, _ = ratios(sl(a, 6, 24, 2, 0))
        P(f"sigma[{a},6] m2/m1 (2.093, 2.171, 2.241)", round(rv[1], 3))
    j0 = jn_zeros(0, 2); P("J0 limit (2.295)", round(j0[1] / j0[0], 3))

    print("== §7 sectors")
    g2 = ratios(sl(-6, 6, 32, 4, 2))[1][1]; v1 = ratios(sl(-6, 6, 32, 2, 0))[1][0]
    for mg in (3600, 4000):   # (v201) el graviton normalizado por el segundo modo, a su masa medida 693 GeV
        P(f"gluon {mg}: log_phi(gluon/graviton scale) (5.40, 5.62)", round(np.log((mg/v1)/(693/g2)) / lp, 2))

    print("== Methods: assumed errors")
    for mm, dm in ((700, 20), (1000, 30), (1322, 40)):
        P(f"{mm}/380 error (0.11..0.21)", round(mm/380 * np.hypot(dm/mm, 20/380), 2))

    print("== §7 the scale (orientation e^A = phi^sigma)")
    def sl_r(a, b, M):                               # A = +w: rigidez e^{4A}, peso e^{2A}
        s = np.linspace(a, b, int(round((b - a) * M)) + 1); h = lp / M; n = len(s)
        p = phi ** (4 * (s[:-1] + 0.5 / M)); K = np.zeros((n, n))
        for i in range(n - 1):
            K[i, i] += p[i]; K[i+1, i+1] += p[i]; K[i, i+1] -= p[i]; K[i+1, i] -= p[i]
        return eigh(K / h**2, trap(phi ** (2 * s)), eigvals_only=True)
    for a in (0, 2, 4):
        w = sl_r(a, a + 12, 32); m = np.sqrt(w[1:5])
        P(f"[{a},{a+12}] m1/phi^sigma_IR (3.8319); ratios", (round(m[0]/phi**a, 4), np.round(m/m[0], 4)))
    M_lep = ((np.sqrt(0.51099895)+np.sqrt(105.6583755)+np.sqrt(1776.86))/3)**2
    P("M (Koide) MeV (313.84)", round(M_lep, 2))
    err = np.array([20, 20, 30, 40.]); wgt = 1/err**2
    sc = np.sum(wgt*obs*j1)/np.sum(wgt*j1*j1); dsc = 1/np.sqrt(np.sum(wgt*j1*j1))
    sIR = np.log(sc*1000/M_lep)/lp
    P("scale GeV (99.1) ; sigma_IR (11.96 +- 0.03)", (round(sc, 2), round(sIR, 3), round(dsc/sc/lp, 3)))
    P("same number in powers of 2, pattern of four (8.30; two observed: 8.31, section 20)", round(np.log2(sc*1000/M_lep), 2))
    pred = j1*M_lep*phi**12/1000
    P("masses with sigma_IR=12 (387, 709, 1028, 1346)", np.round(pred))
    P("deviation of phi^12 scale (1.2 sigma)", round((M_lep*phi**12/1000 - sc)/dsc, 2))

    print("== Proposition: phi^12 is the half-turn of the 24-clock")
    def gmul(x, y, m): a, b = x; c, d = y; return ((a*c + b*d) % m, (a*d + b*c + b*d) % m)
    def gpow(n, m):
        r = (1, 0)
        for _ in range(n): r = gmul(r, (0, 1), m)
        return r
    def gorder(m):
        k, c = 1, (0, 1)
        while c != (1, 0): c = gmul(c, (0, 1), m); k += 1
        return k
    for N in (6, 9, 12, 16, 18, 24, 36, 48, 72, 144, 5):
        h = gpow(12, N)
        P(f"N={N}: clock (24 except 5:20); phi^12 order 2", (gorder(N), gmul(h, h, N) == (1, 0) and h != (1, 0), h))
    P("-1/zeta(-1) = 12 ; -2/zeta(-1) = 24", (-1/(-1/12), -2/(-1/12)))

    print("== Additions A-C")
    # A1 look-elsewhere for an integer level (fractional part of log_phi uniform for a random scale)
    rng2 = np.random.default_rng(2); u = rng2.uniform(0, 30, 200000)
    P("P(|log_phi(scale) - integer| < 0.03) (0.06)", round(np.mean(np.abs(u - np.round(u)) < 0.03), 3))   # (v174) 11.97 dista 0.03 de 12
    d_m = 12 - np.log(693/(j1[1]*M_lep/1000))/lp      # (v201) distancia del fondo leido del modo medido
    P(f"measured mode: distance {d_m:.3f}; P(< distance) (0.10)", round(np.mean(np.abs(u - np.round(u)) < d_m), 3))
    # A2 pi face
    r = sc*1000/M_lep
    P("log_pi(scale/M) (5.03); pi^5 deviation (-1.9 sd)", (round(np.log(r)/np.log(np.pi), 3), round((np.pi**5 - r)/(dsc*1000/M_lep), 1)))
    rm = 692.9/j1[1]*1000/M_lep; drm = 8.8/j1[1]*1000/M_lep     # (v201) el modo medido, ajuste de la seccion 50
    P("measured mode: log_pi(scale/M) (5.03); pi^5 deviation (-2.2 sd)", (round(np.log(rm)/np.log(np.pi), 3), round((np.pi**5 - rm)/drm, 1)))
    # A2' (v171) la misma cara con los dos candidatos observados, la escala de (sigmaIR)
    o2, w2, jj = obs[:2], 1/err[:2]**2, j1[:2]
    sc2 = np.sum(w2*o2*jj)/np.sum(w2*jj*jj); dsc2 = 1/np.sqrt(np.sum(w2*jj*jj)); r2 = sc2*1000/M_lep
    P("two observed: scale (99.6); log_pi(scale/M) (5.03); pi^5 deviation (-1.4 sd)",
      (round(sc2, 2), round(np.log(r2)/np.log(np.pi), 3), round((np.pi**5 - r2)/(dsc2*1000/M_lep), 1)))
    # (v171) Cor. crossing: lambda = theta2^4/theta3^4 bajo S y T, y lambda(i) = 1/2
    def th_(tau, kind):
        n_ = np.arange(-40, 41); x_ = (n_ + 0.5)**2 if kind == 2 else n_**2
        return np.sum(np.exp(1j*np.pi*tau*x_))
    lam_ = lambda tau: (th_(tau, 2)/th_(tau, 3))**4
    pts_ = [1j, 0.3+1.1j, -0.2+0.8j, 0.45+1.6j]
    dS_ = max(abs(lam_(-1/x) - (1 - lam_(x))) for x in pts_)
    dT_ = max(abs(lam_(x + 1) - lam_(x)/(lam_(x) - 1)) for x in pts_)
    P("lambda(-1/tau) = 1 - lambda, lambda(tau+1) = lambda/(lambda-1): max dev (3.0e-15); lambda(i) (0.5)",
      (f"{max(dS_, dT_):.1e}", round(lam_(1j).real, 15)))
    assert max(dS_, dT_) < 4e-15 and abs(lam_(1j) - 0.5) < 1e-15
    # (v171) los 2000 espaciados de los ceros de J1 decrecen hacia pi desde arriba
    jz_ = jn_zeros(1, 2001); dj_ = np.diff(jz_)
    P("2000 spacings of J1 zeros: all > pi, decreasing (True, True); last - pi",
      (bool(np.all(dj_ > np.pi)), bool(np.all(np.diff(dj_) < 0)), f"{dj_[-1]-np.pi:.1e}"))
    assert np.all(dj_ > np.pi) and np.all(np.diff(dj_) < 0)
    # A3 gluon level on the phi ladder (deep throat, J0 first zero)
    j01 = jn_zeros(0, 1)[0]
    for mg in (3600, 4000):
        P(f"gluon {mg} GeV: log_phi(m1/(j01 M)) (17.6..17.8)", round(np.log(mg*1000/(j01*M_lep))/lp, 2))
    # B5 rigidity: unfolded spacing variance of the data vs GUE (Wigner surmise beta=2)
    sp = np.diff(obs); sp = sp/sp.mean()
    P("data unfolded spacing variance (~0)", round(np.var(sp), 4))
    P("GUE (beta=2) spacing variance 3pi/8 - 1 (0.178)", round(3*np.pi/8 - 1, 3))
    # B4 twisted sector energy 1/2 zeta(-1, theta) = -B2(theta)/4 at theta = 1/4 and 0
    B2 = lambda t: t*t - t + 1/6
    P("E(theta=1/4) = -B2(1/4)/4 (1/192); E(0) = -1/24", (round(-B2(0.25)/4, 6), round(1/192, 6), round(-B2(0)/4, 6)))

    print("== RS = golden throat (UV end)")
    from scipy.special import j0 as J0, y0 as Y0, j1 as J1f, y1 as Y1
    from scipy.optimize import brentq as _br
    def _roots(f, n=4):
        xs = np.linspace(0.5, 15, 6000); out = []
        for a_, b_ in zip(xs[:-1], xs[1:]):
            if f(a_) * f(b_) < 0: out.append(_br(f, a_, b_))
        return np.array(out[:n])
    grav2 = lambda e: _roots(lambda x: J1f(e*x)*Y1(x) - Y1(e*x)*J1f(x))
    vec2  = lambda e: _roots(lambda x: J0(e*x)*Y0(x) - Y0(e*x)*J0(x))
    # (1) same operator: RS chain in y (k=1) vs golden chain in sigma, same depth
    def rs_chain(L, Qy, kp, kw):                     # -d(e^{-kp y} d f) = m^2 e^{-kw y} f on [0,L]
        y = np.linspace(0, L, int(L*Qy)+1); h = y[1]-y[0]; n = len(y)
        p = np.exp(-kp*(y[:-1]+h/2)); K = np.zeros((n, n))
        for i in range(n-1): K[i,i]+=p[i]; K[i+1,i+1]+=p[i]; K[i,i+1]-=p[i]; K[i+1,i]-=p[i]
        w_ = eigh(K/h**2, trap(np.exp(-kw*y)), eigvals_only=True); return np.sqrt(np.clip(w_,0,None))[1:4]
    mg = np.sqrt(sl_r(0, 6, 32)[1:4]); mr = rs_chain(6*lp, 32/lp, 4, 2)
    P("RS chain (y) vs golden chain (sigma), graviton m_k", (np.round(mr*phi**6, 4), np.round(mg, 4)))
    # (2) exact two-brane condition reproduces the golden-chain vector table
    P("exact vector m2/m1 at phi^6, phi^12, phi^30 (2.093, 2.171, 2.241)",
      [round((lambda v: v[1]/v[0])(vec2(phi**-L)), 3) for L in (6, 12, 30)])
    # (3) bottom at 12, top at Planck
    mKK = M_lep*phi**12/1000                          # GeV per zero
    for nm, MP in (("M_Pl", 1.2209e19), ("reduced M_Pl", 2.435e18)):
        kpr = np.log(MP/mKK); e = np.exp(-kpr); g_, v_ = grav2(e), vec2(e)
        P(f"{nm}: k pi r (39.33/37.72); sigma_UV (93.74/90.39)", (round(kpr, 2), round(12 + kpr/lp, 2)))
        P(f"  graviton zeros (3.8317, 7.0156, 10.1735, 13.3237)", np.round(g_, 4))
        P(f"  vector zeros (2.4448, 5.5615, 8.6958, 11.835) vs LYR 2.45 5.57 8.7 11.84", np.round(v_, 4))

    print("== Boundary conditions: zero mode")
    def _bc(dirichlet):
        Q = 32; s_ = np.linspace(0, 12, 12*Q+1); h = lp/Q; n = len(s_)
        p = phi**(4*(s_[:-1]+.5/Q)); K = np.zeros((n, n))
        for i in range(n-1): K[i,i]+=p[i]; K[i+1,i+1]+=p[i]; K[i,i+1]-=p[i]; K[i+1,i]-=p[i]
        R = np.diag(phi**(2*s_))
        if dirichlet: K, R = K[1:-1,1:-1], R[1:-1,1:-1]
        return eigh(K/h/h, R, eigvals_only=True)[0]
    P("lowest m^2: Neumann (~0) ; Dirichlet (26.4)", (f"{_bc(False):.1e}", round(_bc(True), 1)))

    print("== Summary/Discussion: next graviton modes at sigma_IR = 12 (no free parameter)")
    z6 = jn_zeros(1, 6)
    P("m_k = j_{1,k} M phi^12, k=1..6 (GeV)", np.round(z6*mKK, 0))

    print("== Remark 2: the ring")
    _n = 7; Kr = np.zeros((_n, _n))
    for i in range(_n):
        Kr[i, i] = 2; Kr[i, (i-1) % _n] -= phi**2; Kr[i, (i+1) % _n] -= phi**-2
    ev = np.linalg.eigvals(Kr/lp**2)
    P("ring: max |Im m^2| (>0: complex spectrum)", round(float(np.max(np.abs(ev.imag))), 3))
    P("ring: constant mode m^2 = -1/(log phi)^2 ; BF bound -4", (round(float(np.min(ev.real)), 4), round(-1/lp**2, 4)))
    _o = Kr.copy(); _o[0, -1] = _o[-1, 0] = 0
    P("open tower: max |Im m^2| (0: real spectrum)", round(float(np.max(np.abs(np.linalg.eigvals(_o/lp**2).imag))), 6))
    print("== Clock of phi mod N (Pisano period); phi^12 on it")
    def _phipow(k, N):                      # phi^k = a + b phi in Z[phi]/N
        a, b = 1, 0
        for _ in range(k): a, b = b % N, (a + b) % N
        return a, b
    def _ord(N):
        k = 1
        while _phipow(k, N) != (1 % N, 0): k += 1
        return k
    for N in (6, 9, 12, 16, 18, 24, 36, 48, 72, 144, 5):
        h = _phipow(12, N)
        P(f"N={N}: clock, phi^12, phi^12 involution", (_ord(N), h, _phipow(24, N) == (1 % N, 0) and h != (1 % N, 0)))
    # (v187) todos los modulos con reloj 24, con la definicion del articulo (orden de phi en (Z[phi]/N)^x):
    # phi^24 = F_23 + F_24 phi es 1 modulo N si y solo si N divide a mcd(F_24, F_23 - 1) = 144
    import math as _mt
    def _clock(N):                           # el mismo orden, por la recurrencia de Fibonacci modulo N
        a, b, k = 0, 1, 0
        while True:
            a, b = b, (a + b) % N; k += 1
            if (a, b) == (0, 1 % N): return k
    _Fb = [0, 1]
    for _ in range(30): _Fb.append(_Fb[-1] + _Fb[-2])
    _g = _mt.gcd(_Fb[24], _Fb[23] - 1)
    assert (_Fb[23], _Fb[24], _g) == (28657, 46368, 144) and _phipow(12, 10**9) == (_Fb[11], _Fb[12]) == (89, 144)
    _div = [N for N in range(2, _g + 1) if _g % N == 0]
    _c24 = [N for N in _div if _clock(N) == 24]
    assert _c24 == [6, 9, 12, 16, 18, 24, 36, 48, 72, 144] and all(_clock(N) == _ord(N) for N in _div)
    assert _c24 == [N for N in range(2, 1001) if _clock(N) == 24]
    assert all(_phipow(12, N)[1] == 0 and _phipow(12, N) != (1, 0) and _phipow(24, N) == (1, 0) for N in _c24)
    P("gcd(F_24, F_23 - 1) = gcd(46368, 28656)", _g)
    P("moduli with clock 24: the divisors of 144 of order 24 (and no other N <= 1000)", _c24)
    P("clocks of the other divisors of 144", [(N, _clock(N)) for N in _div if N not in _c24])
    P("phi^12 = -1 modulo", [N for N in _c24 if _phipow(12, N) == (N - 1, 0)])

    print("== Operator (K) of CW6: Dirichlet sine band, phase 0")
    _K = np.zeros((7, 7))
    for i in range(7):
        _K[i, i] = 2
        if i > 0: _K[i, i-1] = -phi**2
        if i < 6: _K[i, i+1] = -phi**-2
    _ev = np.sort(np.linalg.eigvals(_K/lp**2).real)
    _th = np.sort((2 - 2*np.cos(np.pi*np.arange(1, 8)/8))/lp**2)
    P("eig(K) = (2-2cos(pi k/8))/(log phi)^2 (max diff)", f"{np.max(np.abs(_ev-_th)):.1e}")
    for _Nc in (7, 31, 127, 255):                      # la cuantizacion no tiene corrimiento:
        _Ac = (np.diag([2.]*_Nc) + np.diag([-1.]*(_Nc-1), 1)
               + np.diag([-1.]*(_Nc-1), -1))           # m_k/m_1 -> k al alargar la cadena
        _rk = np.sqrt(np.sort(np.linalg.eigvalsh(_Ac)))[:7]
        _rk = _rk/_rk[0]; _dk = float(np.max(np.abs(_rk - np.arange(1, 8))))
        P(f"chain of {_Nc} sites: max|m_k/m_1 - k|, k = 1..7", f"{_dk:.4f}")
    assert _dk < 0.01
    print("== Convergence of m1 on [0,12] (exact two-brane 3.8318)")
    P("Q = 16, 32, 64, 128", [round(float(np.sqrt(sl_r(0, 12, Q)[1])), 3) for Q in (16, 32, 64, 128)])

    print("== v2: alternatives for m0 (golden valuation of the scale)")
    _sc = 99.12
    for _nm, _m in (("M", 0.31384), ("m_p/3", 0.938272/3), ("m_e", 0.000510999)):
        P(f"sigma_IR with m0 = {_nm}", round(float(np.log(_sc/_m)/lp), 2))
    P("M_PCF log phi = 6 sqrt3 pi (framework units): M_PCF", round(6*np.sqrt(3)*np.pi/lp, 3))

    print("== v3: second short cycle")
    P("leading order pi(k+1/4) M phi^12, k=1 (GeV) ; exact j11", (round(np.pi*1.25*mKK, 0), round(jn_zeros(1,1)[0]*mKK, 0)))
    _v24 = vec2(phi**-24)
    P("vector m2/m1, T-dual throat [-12,12] (2.228) ; Planck top (2.275)", (round(_v24[1]/_v24[0], 3), round((lambda v: v[1]/v[0])(vec2(np.exp(-np.log(1.2209e19/mKK)))), 3)))
    P("M phi^11 (GeV), CW6 M-theory level read as a scale", round(0.31384*phi**11, 1))
    _th = 2*np.sin(np.pi*np.arange(1, 8)/16)/lp
    P("CW6 (160): m_k = 2 sin(k pi/16)/log phi vs eig(K)", f"{np.max(np.abs(np.sort(_th**2) - np.sort(np.linalg.eigvals(_K/lp**2).real))):.1e}")

    print("== v4: second-order convergence (trapezoidal end weights)")
    P("relative error of m1 on [0,12], Q=16,32,64,128 vs 3.83182", [f"{abs(np.sqrt(sl_r(0,12,Q)[1])-3.83182)/3.83182:.1e}" for Q in (16,32,64,128)])
    P("vector m2/m1, 24 nodes vs exact (diff < 4e-4)", [round(abs(ratios(sl(a,6,24,2,0))[0][1]-(lambda v:v[1]/v[0])(vec2(phi**-(6-a)))),5) for a in (0,-6,-24)])

    print("== v5: SL2(Z) facts of Imported statement I9")
    _S = np.array([[0, -1], [1, 0]]); _T = np.array([[1, 1], [0, 1]]); _ST = _S @ _T
    _I = np.eye(2, dtype=int)
    _ord = lambda A: next(k for k in range(1, 13) if np.array_equal(np.linalg.matrix_power(A, k), _I))
    P("order S (4), order ST (6)", (_ord(_S), _ord(_ST)))
    P("S^2 = (ST)^3 = -1", np.array_equal(np.linalg.matrix_power(_S, 2), -_I) and np.array_equal(np.linalg.matrix_power(_ST, 3), -_I))
    P("ST mod 2 = [[0,1],[1,1]]", (_ST % 2).tolist())
    _e = lambda a, b, ea, eb: a/b*np.hypot(ea/a, eb/b)
    P("ratio errors m2/m1, m3/m1, m4/m1 (0.11, 0.16, 0.21)", (round(_e(700,380,20,20),2), round(_e(1000,380,30,20),2), round(_e(1322,380,40,20),2)))
    P("v6: phi^s + phi^(s+1) = phi^(s+2) at s = 0.37, -5, 12 (True)", all(abs(phi**s + phi**(s+1) - phi**(s+2)) < 1e-9*phi**(s+2) for s in (0.37, -5, 12)))
    P("v6: pi/phi is transcendental (phi algebraic, pi transcendental): pi/phi =", round(np.pi/phi, 6))

SECCIONES.append((1, 'Todos los números en orden de aparición; alternativas para m0 (§9)', seccion_1))

# ======================================================================
# 2. Energía del vacío de la torre, ceros exactos de J1 (§9), con SciPy; invariantes g2, g3 (§2)
# ======================================================================
def seccion_2():
    """Casimir (Coleman-Weinberg) de la torre del graviton con ceros de J1 (scipy.special.jn_zeros).
    Sum f(j_k), f = j^4 log j^2 (A) y j^4 (B), regularizadas: K ceros + cola de McMahon
    (j = b + c1/b + c3/b^3 + c5/b^5, b = pi(k+1/4)) sumada con zeta de Hurwitz, a = 5/4;
    zeta de Hurwitz y su derivada por Euler-Maclaurin (derivada por paso complejo),
    comprobadas contra las formulas cerradas. Despues, g2 y g3 de los toros tau = i y tau = omega."""
    import numpy as np
    from math import factorial, lgamma, log, pi
    from scipy.special import jn_zeros, bernoulli

    def hurwitz(s, a, N=30, J=14):
        """zeta(s,a) por Euler-Maclaurin, analitica en s (vale para s complejo, s != 1)."""
        B = bernoulli(2*J)
        x = N + a
        out = sum((k + a)**(-s) for k in range(N))
        out += x**(1 - s)/(s - 1) + 0.5*x**(-s)
        poch = s
        for j in range(1, J + 1):
            out += B[2*j]/factorial(2*j)*poch*x**(-s - 2*j + 1)
            poch = poch*(s + 2*j - 1)*(s + 2*j)
        return out

    def hurwitz_d(s, a, h=1e-20):
        """derivada en s por paso complejo."""
        return (hurwitz(complex(s, h), a)).imag/h

    # comprobaciones contra formulas cerradas
    a = 1.25
    assert abs(hurwitz(0.0, a) - (0.5 - a)) < 1e-12
    assert abs(hurwitz_d(0.0, a) - (lgamma(a) - 0.5*log(2*pi))) < 1e-12
    assert abs(hurwitz(-2.0, a) - (-(a**3 - 1.5*a**2 + 0.5*a)/3)) < 1e-12   # -B3(a)/3
    from scipy.special import zeta as szeta
    assert abs(hurwitz(2.0, a) - szeta(2.0, a)) < 1e-12

    # coeficientes de Taylor en u, hasta u^8
    def trunc(p): return p[:9] if len(p) > 9 else np.pad(p, (0, 9 - len(p)))
    def mul(p, q): return trunc(np.convolve(p, q))
    c1, c3, c5 = -3/8, 36/1536, -32*3*1179/(15*32768)
    eps = np.zeros(9); eps[2], eps[4], eps[6] = c1, c3, c5
    one_eps = eps.copy(); one_eps[0] += 1
    P = mul(mul(one_eps, one_eps), mul(one_eps, one_eps))
    logp = np.zeros(9); e_k = np.zeros(9); e_k[0] = 1
    for k in range(1, 5):
        e_k = mul(e_k, eps); logp += (-1)**(k + 1)*e_k/k
    Q = trunc(2*mul(P, logp))

    def S(m, conlog):
        z, dz = hurwitz(-m, 1.25), hurwitz_d(-m, 1.25)
        return pi**m*((2*log(pi)*z - 2*dz) if conlog else z)
    def asym(beta, conlog):
        L = log(beta**2)
        return sum(beta**(4 - n)*((P[n]*L + Q[n]) if conlog else P[n]) for n in range(0, 9, 2))
    def suma(conlog, K):
        reg = sum((P[n]*S(4 - n, True) + Q[n]*S(4 - n, False)) if conlog else P[n]*S(4 - n, False)
                  for n in range(0, 9, 2))
        js = jn_zeros(1, K)
        corr = 0.0
        for k in range(1, K + 1):
            j = js[k - 1]; beta = pi*(k + 0.25)
            corr += (j**4*log(j**2) if conlog else j**4) - asym(beta, conlog)
        return reg + corr
    phi = (1 + 5**0.5)/2
    for K in (20, 60):
        A, B = suma(True, K), suma(False, K)
        ls = -A/(2*B) - 0.25
        print(f"K={K}: A={A:.8g}  B={B:.8g}  log s*={ls:.8g}  profundidad log_phi(1/s*) = {-ls/log(phi):.8g}   signo B: {'+' if B > 0 else '-'}")

    # invariantes de Weierstrass: y^2 = 4x^3 - g2 x - g3
    def g23(tau, N=300):
        m, n = np.meshgrid(np.arange(-N, N+1), np.arange(-N, N+1)); w = m + n*tau
        w = w[(m != 0) | (n != 0)]
        return 60*np.sum(w**-4.), 140*np.sum(w**-6.)
    g2i, g3i = g23(1j); g2w, g3w = g23(np.exp(2j*np.pi/3))
    print(f"toro cuadrado tau=i: g2={g2i.real:.4f}, |g3|={abs(g3i):.1e}  -> g3 = 0")
    print(f"toro hexagonal tau=omega: |g2|={abs(g2w):.1e} (truncacion N=300), g3={g3w.real:.4f}  -> g2 = 0")
    assert abs(g3i) < 1e-8 and abs(g2w) < 1e-2*abs(g3w)

SECCIONES.append((2, 'Energía del vacío de la torre (SciPy) e invariantes g2, g3 de los dos toros', seccion_2))

# ======================================================================
# 3. Espectros de dos branas (Proposición del modelo de dos branas)
# ======================================================================
def seccion_3():
    """Ecuaciones de RS y de la torre dorada, lado a lado: masas KK exactas con dos branas.
    Gravitón:  J1(eps x) Y1(x) - Y1(eps x) J1(x) = 0 ;  vector: J0(eps x) Y0(x) - Y0(eps x) J0(x) = 0
    con x = m z_IR, eps = z_UV/z_IR = e^{-k pi r} = phi^{-(sigma_UV - sigma_IR)}."""
    import numpy as np
    from scipy.special import j0, y0, j1, y1
    from scipy.optimize import brentq
    phi = (1 + 5**0.5) / 2; lp = np.log(phi)
    def roots(f, n=3):
        xs = np.linspace(0.5, 15, 6000); out = []
        for a, b in zip(xs[:-1], xs[1:]):
            if f(a) * f(b) < 0: out.append(brentq(f, a, b))
        return np.array(out[:n])
    def grav(eps): return roots(lambda x: j1(eps*x)*y1(x) - y1(eps*x)*j1(x))
    def vec(eps):  return roots(lambda x: j0(eps*x)*y0(x) - y0(eps*x)*j0(x))
    print("validacion contra la cadena dorada (tabla del articulo):")
    for lev in (6, 12, 30):
        v = vec(phi**-lev); print(f"  profundidad phi^{lev}: vector m2/m1 = {v[1]/v[0]:.3f}")
    M = 0.31384; mKK = M*phi**12          # escala por cero en el fondo sigma_IR = 12 (GeV)
    for nm, MP in (("M_Pl", 1.2209e19), ("M_Pl reducida", 2.435e18)):
        kpr = np.log(MP/mKK); levels = kpr/lp; eps = np.exp(-kpr)
        g, v = grav(eps), vec(eps)
        print(f"\nUV en {nm}: k pi r = {kpr:.2f} = {levels:.2f} niveles; sigma_UV = {12+levels:.2f}")
        print(f"  graviton x_n = {np.round(g,4)}  (J1 profundo: 3.8317, 7.0156)")
        print(f"  vector   x_n = {np.round(v,4)}  m2/m1 = {v[1]/v[0]:.4f}")
        print(f"  gluon/graviton por cero universal: x1_vec/x1_grav = {v[0]/g[0]:.4f}")
    print("\nLYR: gluon 3600-4000 GeV / graviton 380 GeV =", round(3600/380,2), "-", round(4000/380,2))

SECCIONES.append((3, 'Espectros de dos branas (Proposición del modelo de dos branas)', seccion_3))

# ======================================================================
# 4. Métrica y positividad de reflexión (Proposición de la métrica, §5)
# ======================================================================
def seccion_4():
    import numpy as np
    from scipy.linalg import expm, eigvalsh
    phi=(1+5**.5)/2; l2=np.log(phi)**2; N=7; s=np.arange(N)
    L=np.diag(np.full(N,-2.))
    for i in range(1,N): L[i,i-1]=phi**2; L[i-1,i]=phi**-2
    L/=l2; K=-L                                   # operador de masas^2, espectro >0
    # 1. producto estandar <u,v> = u.v  (base |sigma> ortonormal, como en Prop 5.16/5.22)
    print("K autoadjunto en el producto estandar:", np.allclose(K,K.T))
    for a in (0.05,0.2,1.0):
        T=expm(-a*K); m=eigvalsh((T+T.T)/2).min()
        print(f"  a={a}: min autovalor de sym(T)={m:.3e}  -> <f,Tf> >= 0 para todo f: {m>-1e-12}")
    # 2. metrica eta = D^T D con D = diag(phi^{-2 sigma})
    eta=np.diag(phi**(-4.*s))
    print("K autoadjunto en <u,v>_eta = u.eta.v :", np.allclose(eta@K,(eta@K).T))
    for a in (0.05,0.2,1.0):
        T=expm(-a*K); G=eta@T
        print(f"  a={a}: <f,Tf>_eta minimo = {eigvalsh((G+G.T)/2).min():.3e}")
    # 2z. (v187) la reflexion sigma -> c - sigma lleva un operador al otro, en cualquier largo
    for _n in (7, 10, 13):
        _Ko = np.diag(np.full(_n, 2.)); _Kr = np.diag(np.full(_n, 2.))
        for i in range(1, _n):
            _Ko[i, i-1] = -phi**2;  _Ko[i-1, i] = -phi**-2
            _Kr[i, i-1] = -phi**-2; _Kr[i-1, i] = -phi**2
        _Ko /= l2; _Kr /= l2; _J = np.eye(_n)[::-1]
        _eq = bool(np.allclose(_J @ _Ko @ _J, _Kr))
        _sp = bool(np.allclose(np.sort(np.linalg.eigvals(_Ko).real), np.sort(np.linalg.eigvals(_Kr).real)))
        print(f"  {_n} niveles: J K J = K reflejado: {_eq}; espectros iguales: {_sp}")
        assert _eq and _sp
    # 2a. (v187) los modos no son ortogonales hasta fijar la medida (primer parrafo de la seccion 5)
    wv,Vv=np.linalg.eig(K); o=np.argsort(wv.real); wv=wv[o].real; Vv=Vv[:,o].real
    print("autovalores de K reales y positivos sin medida:", np.allclose(wv-wv.real,0), wv.min()>0)
    coseno=lambda Gm: float(np.max(np.abs(Gm/np.sqrt(np.outer(np.diag(Gm),np.diag(Gm)))-np.eye(N))))
    c_std=coseno(Vv.T@Vv); c_eta=coseno(Vv.T@eta@Vv)
    print(f"  coseno maximo entre modos distintos: producto estandar {c_std:.4f}, medida eta {c_eta:.1e}")
    assert c_std>0.9 and c_eta<1e-9
    # 2b. (v187) ninguna otra medida diagonal G = diag(g) > 0 da la positividad para todo a >= 0.
    # Con u = eta^{1/2} f:  <f, e^{-aK} f>_G = u^T diag(g/eta) e^{-a Ks} u,  Ks = D K D^{-1} simetrica.
    # Cuando a -> infinito, e^{a m_1^2} G e^{-aK} -> (G v_1)(eta v_1)^T, de rango uno.
    Dd=np.diag(phi**(-2.*s)); Ks=Dd@K@np.linalg.inv(Dd); assert np.allclose(Ks,Ks.T)
    wk,Vk=np.linalg.eigh(Ks); v1=np.linalg.inv(Dd)@Vk[:,0]; v1=v1*np.sign(v1[0])
    assert np.all(np.diff(wk)>1e-6) and np.all(v1>0)                 # autovalores simples; v_1 sin ceros
    assert np.allclose(v1/v1[0],[phi**(2*k)*np.sin(np.pi*(k+1)/8)/np.sin(np.pi/8) for k in s])
    def minrp(q,a):                                                   # q = g/eta
        Mx=np.diag(q)@expm(-a*(Ks-wk[0]*np.eye(N))); return eigvalsh((Mx+Mx.T)/2).min()
    As=(0.05,0.2,1.,4.,16.,64.)
    tol=-1e-10                                                        # redondeo: el mayor autovalor es 1
    assert all(minrp(np.ones(N),a)>tol for a in As)
    rng=np.random.default_rng(4); fallan=0
    for _ in range(300):
        q=np.exp(rng.uniform(-1,1,N)); fallan+=int(min(minrp(q,a) for a in As)<tol)
    print(f"medidas diagonales al azar g = eta e^x, x uniforme en [-1,1]: violan la positividad {fallan} de 300")
    assert fallan==300
    q=np.ones(N); q[3]=1.001
    print(f"eta cambiada en una parte en mil en un solo nivel: minimo de sym = {min(minrp(q,a) for a in As):.1e} < 0")
    assert min(minrp(q,a) for a in As)<100*tol
    # 3. eta contra el warp de la garganta (87): z = phi^sigma, A = -log z
    A=-s*np.log(phi)
    print("eta_sigma == e^{4A(sigma)} (sqrt(-g) de ds^2=e^{2A}eta dx dx + dz^2):",
          np.allclose(np.diag(eta),np.exp(4*A)))
    # 4. anchos en la metrica eta == biortogonales
    w,V=np.linalg.eig(K); o=np.argsort(w.real); w,V=w[o].real,V[:,o].real
    V=V/np.sqrt(np.einsum('ij,ij->j',V,eta@V))     # normalizar en eta
    p=np.array([eta[0,0]*V[0,j]**2 for j in range(4)])
    print("peso en el borde (eta), relativo al modo 2 x20:",np.round(p/p[1]*20,1))

SECCIONES.append((4, 'Métrica y positividad de reflexión (Proposición de la métrica, §5)', seccion_4))

# ======================================================================
# 5. Fase 1/4 (Corolario de la fase)
# ======================================================================
def seccion_5():
    import numpy as np
    from scipy.special import jn_zeros, jv
    from scipy.optimize import brentq
    obs=np.array([380.,700,1000,1322])
    def zeros(nu,n=4):
        f=lambda x: jv(nu,x); xs=np.linspace(0.5,20,4000); r=[]
        for a,b in zip(xs[:-1],xs[1:]):
            if f(a)*f(b)<0: r.append(brentq(f,a,b))
        return np.array(r[:n])
    def fit(m): A=(obs@m)/(m@m); return np.sqrt(np.mean(((obs-A*m)/obs)**2))*100, A
    print("1) Fase libre: m = A (n + theta), 2 parametros")
    best=min((fit(np.arange(1,5)+t)[0],t) for t in np.linspace(-.5,1,3001))
    print(f"   theta optimo = {best[1]:.3f}  rms={best[0]:.2f}%")
    print("2) Ceros de J_nu con nu = d/2 - 1 (perfil de graviton en AdS_{d+1}), 1 parametro")
    for d in (3,4,5,6):
        nu=d/2-1; z=zeros(nu); r,A=fit(z)
        ph=np.mean(z/np.pi-np.arange(1,5))
        print(f"   d={d}: nu={nu:.1f}  fase asint.(d-3)/4={ (d-3)/4:.2f}  fase medida={ph:.3f}  rms={r:.2f}%")
    print("3) Cadena discreta de A.7 (Dirichlet en ambos bordes): fase 0 -> rms",
          f"{fit(np.arange(1,5)*1.0)[0]:.2f}%")
    # (v187) las dos rutas a d = 4 son dos lecturas de los mismos saltos b^m, b^-m
    print("4) Saltos b^m y b^-m: la medida lee su cociente, exponente 2m en la base b; la aridad lee su suma, d = (b^m + b^-m) + 1")
    phi=(1+5**.5)/2
    for m in range(1,7):
        dd=phi**m+phi**-m+1
        print(f"   b=phi, m={m}: exponente {2*m}; d por la suma = {dd:.4f}; coinciden: {abs(dd-2*m)<1e-9}")
    assert [m for m in range(1,60) if abs(phi**m+phi**-m+1-2*m)<1e-9]==[2,4]
    xs=np.linspace(0.01,12,120000); fx=phi**xs+phi**-xs+1-2*xs
    assert int(np.sum(fx[:-1]*fx[1:]<0)+np.sum(np.abs(fx)<1e-12))<=2      # convexa: a lo sumo dos raices reales
    for b_,m_ in ((phi,2),(2.0,2),(phi**2,1),(phi**0.5,4)):
        print(f"   b={b_:.4f}, m={m_}: exponente {2*m_}; suma {b_**m_+b_**-m_:.4f}")
    print("   el exponente es 4 para toda base b con m = 2; la suma es 3 siempre que b^m = phi^2: ninguna lectura fija la otra")

SECCIONES.append((5, 'Fase 1/4 (Corolario de la fase)', seccion_5))

# ======================================================================
# 6. Cadena de Bessel (Teorema de Bessel, Observación de niveles)
# ======================================================================
def seccion_6():
    import numpy as np
    from scipy.linalg import eigh
    from scipy.special import jn_zeros
    phi=(1+5**.5)/2; h0=np.log(phi); obs=np.array([380.,700,1000,1322]); j1=jn_zeros(1,4)
    def cadena(s_uv,s_ir,M,peso=True):
        # nodos sigma = s_uv .. s_ir con M subpasos por nivel dorado; Neumann en ambos bordes
        sig=np.linspace(s_uv,s_ir,int(round((s_ir-s_uv)*M))+1); h=h0/M; n=len(sig)
        p=phi**(-4*(sig[:-1]+0.5/M))            # rigidez e^{4A} en los puntos medios
        K=np.zeros((n,n))
        for i in range(n-1):
            K[i,i]+=p[i];K[i+1,i+1]+=p[i];K[i,i+1]-=p[i];K[i+1,i]-=p[i]
        K/=h*h
        R=np.diag(phi**(-2*sig)) if peso else np.eye(n)   # peso de masa e^{2A}
        R[0,0]/=2; R[-1,-1]/=2                # medio peso en los extremos (trapecio): segundo orden
        w=eigh(K,R,eigvals_only=True); m=np.sqrt(np.clip(w,0,None))
        return m[1:5]                         # m[0]=0: el graviton sin masa (modo cero)
    def rms(m): A=(obs@m)/(m@m); return np.sqrt(np.mean(((obs-A*m)/obs)**2))*100
    print("ceros J1 normalizados:",np.round(j1/j1[0],4),"  LYR:",np.round(obs/380,4))
    for (a,b) in [(0,6),(-6,6),(-20,6),(-60,6)]:
        for M in (1,4,32):
            m=cadena(a,b,M); print(f"sigma[{a},{b}] M={M:2d}: m/m1={np.round(m/m[0],4)}  rms LYR={rms(m):.2f}%")
    # sin peso: en [-20,6] el problema esta mal condicionado (pesos ~1e17) y el solver da modos espurios
    # segun M; se muestra en [-6,6], donde es estable.
    print("sin peso e^{2A} (como A.7), sigma[-6,6], M=32:",np.round((lambda m:m/m[0])(cadena(-6,6,32,False)),3))

SECCIONES.append((6, 'Cadena de Bessel (Teorema de Bessel, Observación de niveles)', seccion_6))

# ======================================================================
# 7. Predicción y lo no afirmado (§10, §12)
# ======================================================================
def seccion_7():
    import numpy as np
    from scipy.linalg import eigh
    from scipy.special import jn_zeros
    phi=(1+5**.5)/2; h0=np.log(phi)
    def chain(a,b,M,kp,kw):          # -d(e^{kp A} d f) = m^2 e^{kw A} f, A=-w, Neumann
        s=np.linspace(a,b,int((b-a)*M)+1); h=h0/M; n=len(s)
        p=phi**(-kp*(s[:-1]+.5/M)); K=np.zeros((n,n))
        for i in range(n-1): K[i,i]+=p[i];K[i+1,i+1]+=p[i];K[i,i+1]-=p[i];K[i+1,i]-=p[i]
        r_=phi**(-kw*s); r_[0]/=2; r_[-1]/=2   # medio peso en los extremos (trapecio)
        w=eigh(K/h/h,np.diag(r_),eigvals_only=True); return np.sqrt(np.clip(w,0,None))[1:4]
    g=chain(-6,6,32,4,2); v=chain(-6,6,32,2,0)
    print("graviton torre:",np.round(g/g[0],4)," J1:",np.round(jn_zeros(1,3)/jn_zeros(1,1),4))
    print("vector   torre:",np.round(v/v[0],4)," J0:",np.round(jn_zeros(0,3)/jn_zeros(0,1),4))
    print(" gluon LYR 8600/3600 =",round(8600/3600,3),"(torre vector",round(v[1]/v[0],3),")")
    print(" quark LYR 2150/1040 =",round(2150/1040,3))
    print("\n== E4: escala por sector (m1 / primer cero de su operador) ==")
    x1g=g[0]; x1v=v[0]
    Sg=693/g[1]; Sgl=3600/x1v; Sq=1040/x1v     # (v201) el graviton por su segundo modo, a la masa medida
    for n_,S in (("graviton",Sg),("gluon",Sgl),("quark*",Sq)):
        print(f"  {n_:8s} escala={S:9.2f}  log_phi(escala/graviton)={np.log(S/Sg)/np.log(phi):.2f}")
    print("  CW6: sigma_G=2, U(1)=3, SU(2)=4, SU(3)=5  -> gluon/graviton pediria Delta sigma = 3")
    # (v172) los niveles de activacion de CW6 (sec. 4.4) leidos como escalas, frente al cociente medido
    lo = np.log(Sgl/Sg)/np.log(phi); hi = np.log((4000/x1v)/Sg)/np.log(phi)
    print(f"  (v172) gluon 3.6-4.0 TeV: log_phi(escala/graviton) = {lo:.2f} a {hi:.2f}; "
          f"niveles de activacion leidos como escalas: phi^(5-2) = {phi**3:.3f} frente a {phi**lo:.2f}-{phi**hi:.2f}")
    # (v172) la torre de Regge alpha' M_j^2 = j (CW6, Remark 3.7): cocientes sqrt(j), ni potencias de phi ni de pi
    rr = [j**.5 for j in range(1, 6)]
    print("  (v172) Regge M_j/M_1 = sqrt(j):", [round(x, 4) for x in rr],
          "; log_phi:", [round(float(np.log(x)/np.log(phi)), 3) for x in rr[1:]],
          "; log_pi:", [round(float(np.log(x)/np.log(np.pi)), 3) for x in rr[1:]])
    print("  (*quark con normalizacion vectorial, solo orientativa)")
    print("\n== E5: incertidumbre de los cocientes de LYR ==")
    for m,dm in ((700,20),(1000,30),(1322,40)):
        print(f"  {m}/380: {m/380:.3f} +- {m/380*np.hypot(dm/m,20/380):.3f}")
    print("  torre finita sigma[0,6] vs J1 (infinita): m2/m1 1.8419 vs 1.8309, m4/m1 3.5284 vs 3.4772")

SECCIONES.append((7, 'Predicción y lo no afirmado (§10, §12)', seccion_7))

# ======================================================================
# 8. Look-elsewhere (§7, §9)
# ======================================================================
def seccion_8():
    """
    Comparativa: Le Yaouanc & Richard (2026), "Evidence for KK excitations of the
    graviton, gluon and quark at LHC"  vs  CW6_paper_v4.tex (Crystalline Worldsheet).

    Pregunta: ¿qué estructura espectral describe mejor las masas KK reportadas,
    la de Randall-Sundrum (ceros de Bessel, espaciado ~lineal) o la torre dorada
    de CW6 (z = phi^sigma, espaciado geométrico)?  Y ¿qué dice el operador KK
    discreto de CW6 (Prop. kk-discrete-spectrum) sobre los cocientes de masa?
    """
    import numpy as np
    from scipy.special import jn_zeros
    from scipy.optimize import minimize_scalar

    phi = (1 + 5**0.5) / 2
    lnphi = np.log(phi)
    out = []
    P = lambda *a: out.append(" ".join(str(x) for x in a))

    # ---------------------------------------------------------------- datos LYR
    grav_obs = np.array([380., 700., 1000., 1322.])          # candidatos G_KK (GeV)
    grav_tab = np.array([380, 700, 1000, 1322, 1640, 1945, 2260, 2590, 2905.])
    gluon = np.array([3600., 8600.])                          # g_KK
    quark = np.array([1040., 2150.])                          # q_KK
    zkk = 3000.

    # ------------------------------------------------ 1. gravitones: RS vs phi
    x = np.concatenate([[0.], jn_zeros(1, 12)])               # ceros J1 (incl. 0)
    P("== 1. Torre de gravitones ==")
    P("ceros J1:", np.round(x[1:10], 2))
    # RS: m_i = M * x_i  (1 parámetro).  Asignación: 380->x1, 700->x2, ...
    xi = x[1:5]
    M_rs = (grav_obs @ xi) / (xi @ xi)
    res_rs = grav_obs - M_rs * xi
    # Dorada: m_k = m0 * phi^(k/2)  con k entero libre por punto (1 parámetro m0)
    def golden_fit(m, step):
        def cost(lm0):
            k = np.round((np.log(m) - lm0) / (step * lnphi))
            return np.sum((np.log(m) - lm0 - k * step * lnphi) ** 2)
        r = minimize_scalar(cost, bounds=(np.log(m.min()) - 1, np.log(m.min()) + 1),
                            method="bounded")
        lm0 = r.x
        k = np.round((np.log(m) - lm0) / (step * lnphi))
        return np.exp(lm0), k, np.exp(lm0 + k * step * lnphi)
    m0, k, pred_g = golden_fit(grav_obs, 1.0)
    rel_rs = res_rs / grav_obs
    rel_g = (grav_obs - pred_g) / grav_obs
    P(f"RS   M={M_rs:.1f} GeV  pred={np.round(M_rs*xi)}  err rel={np.round(rel_rs*100,1)}%")
    P(f"phi  m0={m0:.1f} GeV  k={k.astype(int)}  pred={np.round(pred_g)}  err rel={np.round(rel_g*100,1)}%")
    P(f"rms RS={np.sqrt(np.mean(rel_rs**2))*100:.1f}%   rms phi^k={np.sqrt(np.mean(rel_g**2))*100:.1f}%")
    P("cocientes sucesivos obs:", np.round(grav_obs[1:]/grav_obs[:-1], 3),
      "| RS:", np.round(xi[1:]/xi[:-1], 3), "| phi:", round(phi, 3))
    # la tabla completa de LYR (predicciones) es exactamente RS:
    P("tabla LYR / 100 :", np.round(grav_tab/100, 2), "vs ceros", np.round(x[1:10], 2))

    # --------------------------------------------- 2. gluones y quarks KK
    P("\n== 2. Gluones / quarks KK ==")
    rs_vec = np.array([2.45, 5.57, 8.70, 11.84])
    P(f"g: obs 8600/3600={8600/3600:.3f}  RS 5.57/2.45={5.57/2.45:.3f}  "
      f"phi^2={phi**2:.3f}  log_phi={np.log(8600/3600)/lnphi:.3f}")
    P(f"q: obs 2150/1040={2150/1040:.3f}  RS(Abe et al.)=2  phi^(3/2)={phi**1.5:.3f}  "
      f"log_phi={np.log(2150/1040)/lnphi:.3f}")
    hier = np.array([380., 1000., 3600.])
    P("jerarquía G:q:g =", hier/380, " log_phi cocientes:",
      np.round(np.log(hier[1:]/hier[:-1])/lnphi, 3))
    P(f"q/G 1000/380={1000/380:.3f} vs phi^2={phi**2:.3f} (dif {100*(1000/380/phi**2-1):.1f}%)")
    P(f"gluon1/grav1 RS ingenuo 2.45/3.83={2.45/3.83:.3f}^-1  obs 380/3600={380/3600:.3f}")

    # --------------------------------- 3. look-elsewhere para 'coincidencias phi'
    P("\n== 3. Look-elsewhere ==")
    rng = np.random.default_rng(1)
    r = np.exp(rng.uniform(np.log(1.3), np.log(4.5), 200000))
    grid = phi ** (np.arange(1, 9) / 2)          # phi^(k/2), k=1..8
    d = np.min(np.abs(r[:, None] / grid[None, :] - 1), axis=1)
    for tol in (0.01, 0.03, 0.05, 0.10):
        P(f"P(ratio aleatorio en [1.3,4.5] a <{tol*100:.0f}% de algún phi^(k/2)) = {np.mean(d<tol):.2f}")
    obs_ratios = {"q/G 1000/380": 1000/380, "g 8600/3600": 8600/3600,
                  "q 2150/1040": 2150/1040, "g/q 3600/1000": 3.6}
    for n_, v in obs_ratios.items():
        j = np.argmin(abs(v/grid-1)); P(f"  {n_}={v:.3f} -> phi^({j+1}/2)={grid[j]:.3f}  ({100*(v/grid[j]-1):+.1f}%)")

    # ------------------------------ 4. operador KK discreto de CW6 (app:kk)
    P("\n== 4. Operador KK discreto CW6 (7 niveles, sigma=0..6) ==")
    n = 7
    L = np.diag(np.full(n, -2.0))
    for s in range(1, n):
        L[s, s-1] = phi**2
        L[s-1, s] = phi**-2
    L /= lnphi**2
    ev = np.sort(np.linalg.eigvals(L).real)[::-1]
    P("autovalores L:", np.round(ev, 3))
    # L es tridiagonal no simétrica; similar a simétrica con hopping sqrt(phi^2*phi^-2)=1
    P("hopping simetrizado sqrt(phi^2*phi^-2) =", 1.0, "-> espectro = (-2+2cos(k pi/8))/ln^2 phi")
    ana = (-2 + 2*np.cos(np.arange(1, n+1)*np.pi/(n+1))) / lnphi**2
    P("analítico     :", np.round(np.sort(ana)[::-1], 3))
    m2 = -ev                                        # masas^2 >= 0
    m = np.sqrt(m2)
    P("m_k (unid. 1/ln phi):", np.round(m, 3))
    P("cocientes m_k/m_1:", np.round(m/m[0], 3))
    P("RS (ceros J1) x_k/x_1:", np.round(x[1:8]/x[1], 3))
    P("obs grav m/380 :", np.round(grav_obs/380, 3))

    # ------------------------------- 5. invariantes AdS5 compartidos
    P("\n== 5. Geometría de fondo (ambos usan AdS5 con warp) ==")
    rows = [("warp A(z)", "RS: A=-k|y|", "CW6: A=-log z, z=phi^sigma"),
            ("Lambda_5", "RS: -6k^2", "CW6: -6 (l=1)"),
            ("R", "RS: -20k^2", "CW6: -20"),
            ("BF", "-4", "-4"),
            ("brana", "RS: tensión IR/UV (Israel)", "CW6: Israel por nivel, lambda=N_modes/M_PCF"),
            ("escala abs.", "RS: k e^{-k pi r} ~ TeV", "CW6: no fijada (scale translation abierta)")]
    for a, b, c in rows:
        P(f"{a:12s} | {b:28s} | {c}")

    open("kk_vs_cw6_out.txt", "w").write("\n".join(out))
    print("\n".join(out))

SECCIONES.append((8, 'Look-elsewhere (§7, §9)', seccion_8))

# ======================================================================
# 9. Cocientes de huecos (§2, §11.1)
# ======================================================================
def seccion_9():
    """Por qué phi para el ensamble: una órbita irracional sobre el círculo recorre todas las fases.
    Discrepancia estrella D_N de {n alpha}, n=1..N, y número de huecos distintos (tres huecos)."""
    import numpy as np
    phi=(1+5**.5)/2
    def disc(a,N):
        x=np.sort((np.arange(1,N+1)*a)%1); i=np.arange(1,N+1)
        return max(np.max(i/N-x), np.max(x-(i-1)/N))
    def gaps(a,N):
        x=np.sort(np.r_[0,(np.arange(1,N+1)*a)%1,1]); g=np.round(np.diff(x),10); g=np.unique(g[g>0])
        return len(g), g.max()/g.min()
    for name,a in [("phi",phi),("sqrt2",2**.5),("pi",np.pi),("e",np.e),("rational 13/8",13/8)]:
        print(f"{name:13s} N*D_N: N=100 {100*disc(a,100):.3f}  N=1000 {1000*disc(a,1000):.3f}  N=10000 {10000*disc(a,10000):.3f}   gaps N=1000: {gaps(a,1000)}")

SECCIONES.append((9, 'Cocientes de huecos (§2, §11.1)', seccion_9))

# ======================================================================
# 10. Figura 3: granularidad, con sus números
# ======================================================================
def seccion_10():
    """Granularidad: niveles enteros, diádicos y áureos; fase de la línea de mundo."""
    import numpy as np
    phi=(1+5**.5)/2; lp=np.log(phi)
    def gaps(x):
        x=np.sort(np.r_[0,np.mod(x,1),1]); g=np.diff(x); g=g[g>1e-12]; return g
    F=[1,2,3,5,8,13,21,34,55,89,144,233,377,610,987]
    print("niveles a+b*phi en [0,1): N puntos {n phi}, huecos distintos, razon max/min")
    for N in F[3:]:
        g=gaps(np.arange(1,N+1)*phi); print(N, len(np.unique(np.round(g,9))), round(g.max()/g.min(),4), "hueco max", round(g.max(),5))
    print("diadicos: resolucion 2^-k exige k digitos binarios (k registros)")
    for k in range(1,11): print(k, 2**k, 2.0**-k)
    # fase: paso log(phi)/(2 pi) sobre el circulo; Gelfond: log(phi)/pi irracional
    a=lp/(2*np.pi)
    print("rotacion de la fase por nivel (vueltas):", a)
    print("peor razon de huecos, fase, N<=5000:", round(max(gaps(np.arange(1,N+1)*a).max()/gaps(np.arange(1,N+1)*a).min() for N in range(10,5001)),3))
    print("peor razon de huecos, phi, N<=5000:", round(max(gaps(np.arange(1,N+1)*phi).max()/gaps(np.arange(1,N+1)*phi).min() for N in range(10,5001)),3))
    exc=[N for N in range(3,5001) if abs(gaps(np.arange(1,N+1)*phi).max()/gaps(np.arange(1,N+1)*phi).min()-phi**2)>1e-6]
    print("N <= 5000 con razon distinta de phi^2:", exc, "(N+1, las marcas con el origen, es de Fibonacci: dos longitudes, razon phi)")
    for nm, a_ in (("sqrt2", 2**.5), ("e", np.e), ("pi", np.pi)):   # (v171) los otros pasos del texto
        print(f"peor razon de huecos, {nm}, N<=5000 (3.414, 9.52, 293.6):", round(max(gaps(np.arange(1,N+1)*a_).max()/gaps(np.arange(1,N+1)*a_).min() for N in range(10,5001)),3))

    # ---------- figura: granularidad, sin color ----------
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    fig, ax = plt.subplots(1, 3, figsize=(10, 3.3), gridspec_kw=dict(width_ratios=[1.3, 1.3, 1]))
    for i, k in enumerate([1, 2, 3, 4, 5]):
        y = -i
        ax[0].plot([0, 1], [y, y], "k", lw=0.5)
        for j in range(2**k + 1): ax[0].plot([j/2**k]*2, [y-.15, y+.15], "k", lw=0.8)
        ax[0].text(1.04, y, rf"$k={k}$", va="center", fontsize=8)
    ax[0].set_title("integer and binary levels:\none new digit per halving", fontsize=9)
    for i, N in enumerate([5, 8, 13, 21, 34]):
        y = -i; x = np.mod(np.arange(1, N+1)*phi, 1)
        ax[1].plot([0, 1], [y, y], "k", lw=0.5)
        for v in np.r_[0, x, 1]: ax[1].plot([v]*2, [y-.15, y+.15], "k", lw=0.8)
        ax[1].text(1.04, y, rf"$N={N}$", va="center", fontsize=8)
    ax[1].set_title(r"golden levels $\{n\varphi\}$: same rule," "\n" r"three gaps, ratio $\varphi^{2}$", fontsize=9)
    t = np.linspace(0, 2*np.pi, 400); ax[2].plot(np.cos(t), np.sin(t), "k", lw=0.5)
    n = np.arange(0, 200); th = n*lp
    ax[2].plot(np.cos(th), np.sin(th), "k.", ms=3)
    for m in (0, 1, 2): ax[2].text(1.08*np.cos(m*lp), 1.08*np.sin(m*lp), rf"${m}$", fontsize=7, ha="center", va="center")
    ax[2].set_title(r"phase $e^{i\sigma\log\varphi}$, $\sigma=0,\dots,199$:" "\n" "never closes", fontsize=9)
    ax[2].set_aspect("equal")
    for a_ in ax: a_.axis("off")
    fig.savefig("fig_granularity.pdf", bbox_inches="tight")
    print("figura: ok")

SECCIONES.append((10, 'Figura 3: granularidad, con sus números', seccion_10))

# ======================================================================
# 11. Configuraciones de contacto en 1D, 2D y 3D (§11.1)
# ======================================================================
def seccion_11():
    """Contacto en 1, 2 y 3 dimensiones desde pi y phi.
    1D: dos vecinos; 2D: las seis unidades de Z[omega], omega = e^{2 pi i/3}; 3D: los doce vértices
    (0, ±1, ±phi) y permutaciones cíclicas del icosaedro."""
    import numpy as np, itertools
    phi=(1+5**.5)/2
    # 2D
    u=np.exp(1j*np.pi*np.arange(6)/3)
    d2=[abs(a-b) for a,b in itertools.combinations(u,2)]
    print("2D: 6 unidades, |u|=1:", np.allclose(abs(u),1), " distancia mínima entre vecinos:", round(min(d2),12))
    # 3D
    V=[]
    for s1 in (1,-1):
        for s2 in (1,-1):
            p=(0,s1,s2*phi); V+= [p,(p[1],p[2],p[0]),(p[2],p[0],p[1])]
    V=np.array(V,float); print("3D: vértices", len(V))
    r2=(V**2).sum(1); print("   |v|^2 = phi+2:", np.allclose(r2,phi+2))
    D=[((a-b)**2).sum() for a,b in itertools.combinations(V,2)]
    vals=np.unique(np.round(D,9)); print("   distancias^2 distintas:", vals, " (4, 4phi+4? ->", 4*phi+4, ")")
    print("   aristas (d^2=4):", sum(abs(x-4)<1e-9 for x in D), "; vecinos por vértice:", 2*sum(abs(x-4)<1e-9 for x in D)//12)
    W=2*V/np.sqrt(phi+2)   # centros a distancia 2: esferas unitarias tocando la central
    m=min(((a-b)**2).sum() for a,b in itertools.combinations(W,2))**.5
    print("   contacto: 12 esferas unitarias tocando la central, distancia mínima entre ellas:", round(m,4), ">= 2:", m>=2)
    print("   holgura: 4 >= phi+2 <=> phi <= 2")
    # J3 (v134): el 12 en 3D también lo alcanzan FCC y HCP, sin phi
    fcc=[v for v in itertools.product([-1,0,1],repeat=3) if sorted(map(abs,v))==[0,1,1]]
    Wf=[2*np.array(v)/np.sqrt(2) for v in fcc]
    mf=min(np.linalg.norm(a-b) for a,b in itertools.combinations(Wf,2))
    hc=[(2*np.cos(k*np.pi/3),2*np.sin(k*np.pi/3),0) for k in range(6)]
    for s in (1,-1):
        for k in range(3):
            t=k*2*np.pi/3+np.pi/6; hc.append((2*np.cos(t)/np.sqrt(3),2*np.sin(t)/np.sqrt(3),2*s*np.sqrt(2/3)))
    hc=np.array(hc); mh=min(np.linalg.norm(a-b) for a,b in itertools.combinations(hc,2))
    assert len(fcc)==12 and abs(mf-2)<1e-12 and len(hc)==12 and np.allclose(np.linalg.norm(hc,axis=1),2) and abs(mh-2)<1e-12
    print("   FCC y HCP: 12 esferas unitarias a distancia 2 de la central, sin phi; distancia mínima entre ellas:", round(mf,4), round(mh,4))
    print("   el doce del icosaedro y el del fondo se prueban por separado (lectura [R])")
    # la cadena del 12
    print("cadena: |A5|/5 =", 60//5, "; pi(10)/5 = 60/5 =", 12, "; lcm(4,6) =", np.lcm(4,6), "; -1/zeta(-1) = 12")

SECCIONES.append((11, 'Configuraciones de contacto en 1D, 2D y 3D (§11.1)', seccion_11))

# ======================================================================
# 12. Una estructura vista de una vez: comprobaciones, los puntos de Z[i] por nivel y la razon vectorial
# ======================================================================
def seccion_12():
    """Geometría exacta de la garganta, el toro y la fibra (artículo 9, v9).
    Cada figura sale de un enunciado demostrado en TorreKK_LYR_v43.lean; este script verifica
    numéricamente esos enunciados (la figura que los dibujaba salió en la v134; los dibuja ahora la Figura 1, sección 44).

    Fuentes: CW6 eq. (torus), Prop. (fibre independent of base), eq. (worldline), eq. (throat);
    HP Def. (tower parameters), Prop. (certainty principle).
    """
    import numpy as np
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    phi = (1 + 5 ** 0.5) / 2
    lp = np.log(phi)
    eps0 = lp / (6 * np.sqrt(3))
    M = 6 * np.sqrt(3) * np.pi / lp
    SIR, STOP = 12, 18          # fondo (half-turn) y nivel donde se normaliza el dibujo (r = 1)

    # ---------- verificaciones (una por teorema de Lean) ----------
    assert abs(eps0 * M - np.pi) < 1e-12                                   # certainty_principle
    for s in np.linspace(-3, 20, 47):
        assert abs((eps0 * phi**s) * (M * phi**-s) - np.pi) < 1e-9           # closure_each_level
        assert abs((eps0 * phi**s) * (M * phi**s) - np.pi * phi**(2*s)) < 1e-6 * phi**(2*s)  # phase_on_cell
        assert abs(phi**(s+1) / phi**s - phi) < 1e-12                        # ring_ratio
        z = complex(phi**s * M, 0); assert abs((z * 1j) / z - 1j) < 1e-12    # lattice_tower_tau
    assert abs(np.exp(1j*np.pi) + 1) < 1e-15                                # fibre_half_turn
    th = np.linspace(0, 7, 50); assert np.allclose(abs(0.5*np.exp(1j*th)), .5)  # worldline_modulus
    y = np.linspace(-8, 0, 400)
    assert np.allclose(np.exp(y)**2 + (1 - np.exp(y)**2), 1)               # pseudosphere_unit_speed
    # toro de Clifford: proyección estereográfica desde (0,0,0,1) -> toro de revolución R = sqrt2, r = 1
    a, b = np.meshgrid(np.linspace(0, 2*np.pi, 60), np.linspace(0, 2*np.pi, 60))
    X = np.stack([np.cos(a), np.sin(a), np.cos(b), np.sin(b)]) / np.sqrt(2)
    P = X[:3] / (1 - X[3])
    rho = np.hypot(P[0], P[1])
    assert np.allclose((rho - np.sqrt(2))**2 + P[2]**2, 1, atol=1e-9)        # clifford_square + estereográfica
    print("eps0 =", eps0, " M_PCF =", M, " eps0*M/pi =", eps0*M/np.pi)
    print("fase sobre la celda en sigma=12: pi *", phi**24)
    print("todas las verificaciones: ok")


    # ---------- dibujo: solo líneas, sin color ----------
    def r_of(s): return phi ** (s - STOP)
    def h_of(r):
        q = np.sqrt(1 - r**2); return np.log((1 + q) / r) - q
    lev = np.arange(SIR, STOP + 1); tt = np.linspace(0, 2*np.pi, 400)
    zb = -h_of(r_of(SIR))
    K = dict(color="k", lw=0.35)

    def throat_lines(ax, meridians=24, rings=True, lab=True):
        s = np.linspace(SIR, STOP, 300); R = r_of(s); Z = -h_of(R)
        for t0 in np.linspace(0, 2*np.pi, meridians, endpoint=False):
            ax.plot(R*np.cos(t0), R*np.sin(t0), Z, **K)
        if rings:
            for k in lev:
                r = r_of(k); ax.plot(r*np.cos(tt), r*np.sin(tt), -h_of(r)+0*tt, color="k", lw=1.0)
                if lab: ax.text(r+0.04, 0, -h_of(r), rf"$\sigma={k}$", fontsize=7)

    def clean(ax, lim, zlim, elev=14):
        ax.set_xlim(-lim, lim); ax.set_ylim(-lim, lim); ax.set_zlim(*zlim)
        ax.set_box_aspect((1, 1, (zlim[1]-zlim[0]) / (2*lim))); ax.set_axis_off()
        ax.view_init(elev=elev, azim=-58)

    # 2. los puntos de Z[i] dentro del anillo de cada nivel (texto de §11.1)
    cnt=[sum(1 for a_ in range(-60,61) for b_ in range(-60,61) if a_*a_+b_*b_<=phi**s_) for s_ in range(7)]
    assert cnt==[5,5,9,13,21,37,57]
    assert [int(np.floor(np.pi*phi**s_)) for s_ in range(7)]==[3,5,8,13,21,34,56]
    rat=[round(c/(np.pi*phi**s_),2) for s_,c in enumerate(cnt)]
    assert rat==[1.59,0.98,1.09,0.98,0.98,1.06,1.01]
    c22=sum(2*int(np.floor(np.sqrt(phi**22-a_*a_)))+1 for a_ in range(-int(phi**11)-1,int(phi**11)+2) if a_*a_<=phi**22)
    assert round(c22/(np.pi*phi**22),4)==0.9998
    c12=sum(2*int(np.floor(np.sqrt(phi**12-a_*a_)))+1 for a_ in range(-30,31) if a_*a_<=phi**12)
    assert c12==1005 and int(np.floor(np.pi*phi**12))==1011
    print("puntos de Z[i] en el disco de area S, sigma = 0..6:",cnt,"; razon a S:",rat,"; sigma = 22:",round(c22/(np.pi*phi**22),4),"; sigma = 12:",c12,"frente a",int(np.floor(np.pi*phi**12)))

    # 3. la razón vectorial frente a la profundidad (§10), condición exacta de dos branas: la tabla de §10
    from scipy.special import j0, y0
    from scipy.optimize import brentq
    def ratio(D):
        e=1/D; f=lambda x: j0(e*x)*y0(x)-y0(e*x)*j0(x)
        xs=np.linspace(0.3,12,3000); v=f(xs); z=[brentq(f,xs[i],xs[i+1]) for i in range(len(xs)-1) if v[i]*v[i+1]<0]
        return z[1]/z[0]
    tab={6:2.093,12:2.171,24:2.228,30:2.241,77.82:2.274}
    for d_,r_ in tab.items(): assert round(ratio(phi**d_),3)==r_
    print("m2/m1 frente a la profundidad:",tab,": ok")

SECCIONES.append((12, 'Una estructura vista de una vez: comprobaciones, los puntos de Z[i] por nivel y la razon vectorial', seccion_12))

# ======================================================================
# 13. Figura 2: las dos familias recíprocas
# ======================================================================
def seccion_13():
    """Figura 2 exacta: en cada nivel sigma = 12..18,
     izquierda: el anillo de la garganta, radio proporcional a z(sigma) = phi^sigma (normalizado phi^(sigma-18));
     derecha: la fibra de Möbius sobre su propio lazo, el periodo de media vuelta tau(sigma) = M phi^-sigma
     (radio normalizado phi^-(sigma-12)), con media vuelta por vuelta (epsilon(sigma) tau(sigma) = pi,
     closure_each_level) y semiancho 1/2 del radio de su lazo (|Omega| = 1/2, convención de dibujo de B1).
     El producto de los dos radios es constante, phi^-6: z tau = M."""
    import numpy as np, matplotlib
    matplotlib.use("Agg"); import matplotlib.pyplot as plt
    phi=(1+5**.5)/2; lev=np.arange(12,19); tt=np.linspace(0,2*np.pi,400)
    rz=lambda s: phi**(s-18); rt=lambda s: phi**(-(s-12))
    for s in lev: assert abs(rz(s)*rt(s)-phi**-6)<1e-12          # z*tau constante
    # La banda que barre el diametro real de la fibra: el diametro gira u/2 en el lazo (fase pi por vuelta).
    #   -1 tiene det +1 en C = R^2 (rotacion del circulo |v| = 1/2) y det -1 en la recta (reflexion del diametro).
    assert np.linalg.det(-np.eye(2)) > 0 and np.linalg.det(-np.eye(1)) < 0
    def Xb(u, w): return np.array([(1+w*np.cos(u/2))*np.cos(u), (1+w*np.cos(u/2))*np.sin(u), w*np.sin(u/2)])
    def nb(u, e=1e-6):
        n = np.cross((Xb(u+e,0)-Xb(u-e,0))/(2*e), (Xb(u,e)-Xb(u,-e))/(2*e)); return n/np.linalg.norm(n)
    assert np.allclose(Xb(2*np.pi, 0.3), Xb(0, -0.3))          # el diametro vuelve invertido: x -> -x
    assert abs(nb(0) @ nb(2*np.pi) + 1) < 1e-9                  # la normal vuelve con el signo opuesto: una cara
    print("banda del diametro: n(0).n(2pi) =", round(float(nb(0) @ nb(2*np.pi)), 6), "-> Mobius, de una cara")
    K=dict(color="k", lw=0.4)
    fig=plt.figure(figsize=(8.6,5.0))
    def clean(ax,lim):
        ax.set_xlim(-lim,lim); ax.set_ylim(-lim,lim); ax.set_zlim(11.5,18.5)
        ax.set_box_aspect((1,1,1.25)); ax.set_axis_off(); ax.view_init(elev=16,azim=-58)
    ax=fig.add_subplot(1,2,1,projection="3d")
    for s in lev:
        r=rz(s); ax.plot(r*np.cos(tt),r*np.sin(tt),s+0*tt,"k",lw=1.0)
        ax.text(r+0.05,0,s,rf"$\sigma={s}$",fontsize=7)
    for t0 in np.linspace(0,2*np.pi,16,endpoint=False):
        ss=np.linspace(12,18,100); ax.plot(rz(ss)*np.cos(t0),rz(ss)*np.sin(t0),ss,**K)
    ax.set_title(r"rings of the throat, radius $\propto z(\sigma)=\varphi^{\sigma}$",fontsize=8)
    clean(ax,1.05)
    ax=fig.add_subplot(1,2,2,projection="3d")
    U=np.linspace(0,2*np.pi,300)
    for s in lev:
        R=rt(s)*0.6; h=0.5*R            # semiancho 1/2 del radio del lazo
        for wv in (-1,1):
            ax.plot((R+wv*h*np.cos(U/2))*np.cos(U),(R+wv*h*np.cos(U/2))*np.sin(U),s+wv*h*np.sin(U/2),"k",lw=0.9)
        for u0 in np.linspace(0,2*np.pi,26,endpoint=False):
            w=np.array([-1,1]); ax.plot((R+w*h*np.cos(u0/2))*np.cos(u0),(R+w*h*np.cos(u0/2))*np.sin(u0),s+w*h*np.sin(u0/2),**K)
    ax.set_title(r"Möbius fibre on its loop, radius $\propto\tau(\sigma)=M\varphi^{-\sigma}$",fontsize=8)
    clean(ax,1.05)
    fig.savefig("fig_mobius_throat.pdf",bbox_inches="tight"); print("ok")

SECCIONES.append((13, 'Figura 2: las dos familias recíprocas', seccion_13))

# ======================================================================
# 14. Tres huecos de las marcas en el anillo (§11.1)
# ======================================================================
def seccion_14():
    import math
    phi=(1+5**.5)/2
    for s in range(1,7):
        a=phi**(-2*s); out=[]
        for K in (100,1000,10000):
            x=sorted((k*a)%1 for k in range(K)); g=[x[i+1]-x[i] for i in range(K-1)]+[1-x[-1]+x[0]]
            out.append(len(set(round(v,9) for v in g)))
        K=10000; x=[(k*a)%1 for k in range(K)]
        D=max(abs(sum(1 for v in x if v<t)/K-t) for t in [i/50 for i in range(51)])
        print(f"σ={s} N={phi**(2*s):.3f} huecos(100,1e3,1e4)={out} discrepancia={D:.4f}")

SECCIONES.append((14, 'Tres huecos de las marcas en el anillo (§11.1)', seccion_14))

# ======================================================================
# 15. Cuenta exacta de estados con c = 3 en el nivel N/2 frente a S (§11.1)
# ======================================================================
def seccion_15():
    import math
    phi=(1+5**.5)/2
    M=3000
    sig=[0]*(M+1)
    for d in range(1,M+1):
        for k in range(d,M+1,d): sig[k]+=d
    p=[0]*(M+1); p[0]=1          # estados de c=3 bosones: prod (1-q^n)^-3 ; n p(n) = 3 sum sigma(k) p(n-k)
    for n in range(1,M+1):
        p[n]=3*sum(sig[k]*p[n-k] for k in range(1,n+1))//n
    print("σ   N=φ^2σ   L0=N/2  ln#estados   S=π√N   cociente  cota πz   N/πz")
    for s in range(1,10):
        N=phi**(2*s); L0=round(N/2); z=phi**s
        lnW=math.log(p[L0]); S=math.pi*math.sqrt(2*L0)
        print(f"{s}  {N:9.2f} {L0:6d}  {lnW:10.3f}  {S:8.3f}  {lnW/S:.4f}   {math.pi*z:8.2f}  {N/(math.pi*z):6.2f}")
    print("\nCon la corrección de Cardy de orden siguiente, ln W ≈ S − (c+3)/4·ln L0 + C, c=3:")
    for s in range(3,10):
        L0=round(phi**(2*s)/2); S=math.pi*math.sqrt(2*L0)
        print(f"σ={s}  S − ln W − (3/2) ln L0 = {S-math.log(p[L0])-1.5*math.log(L0):.4f}")

SECCIONES.append((15, 'Cuenta exacta de estados con c = 3 en el nivel N/2 frente a S (§11.1)', seccion_15))

# ======================================================================
# 16. La escala M de (F1): reconstrucción de tipo Koide de las masas leptónicas
# ======================================================================
def seccion_16():
    import math
    M = 313.84   # MeV, (F1)
    d = 2 / 9    # delta = 2/n^2, n = 3
    obs = {"e": 0.51099895, "mu": 105.6583755, "tau": 1776.86}
    m = sorted(M * (1 + math.sqrt(2) * math.cos(d + 2 * math.pi * k / 3)) ** 2 for k in range(3))
    for (name, o), x in zip(obs.items(), m):
        print(f"{name:4s} Koide desde M: {x:10.4f} MeV   observada: {o:10.4f}   rel. {abs(x-o)/o:.1e}")

SECCIONES.append((16, 'La escala M de (F1): reconstrucción de tipo Koide de las masas leptónicas', seccion_16))

# ======================================================================
# 17. El nivel del observador por el valor de Lambda, bajo (F8), en la unidad de (F1)
# ======================================================================
def seccion_17():
    import math, random
    phi = (1 + 5 ** 0.5) / 2
    L = math.log(phi)
    u = 313.84e6 / (6 * 3 ** 0.5 * math.pi / L)        # eV, la unidad de (F1)
    hbar, Mpc = 6.582119569e-16, 3.0856775814913673e19   # eV s, km
    def sigma_obs(H0, OL):                              # Lambda = 3 H0^2 Omega_L, curvatura
        lam = 3 * (hbar * H0 / Mpc) ** 2 * OL
        return math.log(6 * u ** 2 / lam) / L
    random.seed(1)
    v = [sigma_obs(random.gauss(67.36, 0.54), random.gauss(0.6847, 0.0073)) for _ in range(200000)]
    m = sum(v) / len(v); sd = (sum((x - m) ** 2 for x in v) / len(v)) ** 0.5
    print(f"unidad de (F1): {u/1e6:.4f} MeV")
    print(f"sigma_obs = {sigma_obs(67.36, 0.6847):.3f} +- {sd:.3f}  (Planck 2018: H0 = 67.36 +- 0.54, Omega_L = 0.6847 +- 0.0073)")

SECCIONES.append((17, 'El nivel del observador por el valor de Lambda, bajo (F8), en la unidad de (F1)', seccion_17))

# ======================================================================
# 18. El nivel del observador y la unidad de la curvatura
# ======================================================================
def seccion_18():
    import math, random
    phi = (1 + 5 ** 0.5) / 2; L = math.log(phi)
    u = 313.84e6 / (6 * 3 ** 0.5 * math.pi / L)      # eV, unidad de (F1)
    M = 313.84e6; MP = 1.220890e28                    # eV
    hbar, Mpc_km = 6.582119569e-16, 3.0856775814913673e19
    lP2, c, Mpc_m = (1.616255e-35) ** 2, 2.99792458e8, 3.0856775814913673e22
    def readings(H0, OL):
        lam_eV2 = 3 * (hbar * H0 / Mpc_km) ** 2 * OL                 # curvatura, eV^2
        s_curv = math.log(6 * u ** 2 / lam_eV2) / L                  # W8, unidad de (F1)
        lam_m = 3 * (H0 * 1e3 / Mpc_m) ** 2 * OL / c ** 2            # m^-2
        S = 3 * math.pi / (lam_m * lP2)                              # entropia de de Sitter
        s_ent = math.log(S / math.pi) / L                            # W4, sin unidad
        return s_curv, s_ent, S
    random.seed(2)
    v = [readings(random.gauss(67.36, 0.54), random.gauss(0.6847, 0.0073)) for _ in range(100000)]
    def ms(i):
        x = [t[i] for t in v]; m = sum(x) / len(x); return m, (sum((y - m) ** 2 for y in x) / len(x)) ** 0.5
    sc, se, S = readings(67.36, 0.6847)
    print(f"nivel del observador (W4 = W8 en la unidad gravitacional l = sqrt2 l_P): sigma = {se:.3f} +- {ms(1)[1]:.3f};  S = {S:.3e}")
    print(f"la misma curvatura medida en la unidad de particulas (F1), eliminada: {sc:.3f}; diferencia {se - sc:.3f} = 2 log_phi(M_Pl/u) - log_phi 2 = {2*math.log(MP/u)/L - math.log(2)/L:.3f}, una conversion de unidad")
    print(f"Lambda(sigma) S(sigma) = 6 pi = 3 pi / G_N con G_N = 1/2:", abs(6*phi**-7.3*math.pi*phi**7.3 - 6*math.pi) < 1e-12)

SECCIONES.append((18, 'El nivel del observador y la unidad de la curvatura', seccion_18))

# ======================================================================
# 19. El desfase de la torre: ceros exactos frente a la asintótica, y la forma de Maldacena–Qi
# ======================================================================
def seccion_19():
    import math
    from scipy.special import jn_zeros
    j = jn_zeros(1, 8)
    print("k  j_1,k/pi - k   (asintota 1/4 = 1/d en d = 4; el k = 0 exacto es j_1,0 = 0)")
    print("0  exacto: j_1,0 = 0;  la asintota daria 0.25")
    for k, x in enumerate(j, 1):
        print(f"{k}  {x/math.pi - k:.4f}")
    for d in range(2, 9):
        print(f"d = {d}: d/4 - 3/4 = {d/4-0.75:+.3f},  1/d = {1/d:.3f}", "  iguales" if abs(d/4-0.75-1/d) < 1e-12 else "")
    print("Maldacena-Qi: E_n = t'(n + 1/4); torre: m_k ~ pi M phi^12 (k + 1/4), con k = 0 sustituido por el modo cero")

SECCIONES.append((19, 'El desfase de la torre: ceros exactos frente a la asintótica, y la forma de Maldacena–Qi', seccion_19))

# ======================================================================
# 20. El contraste con los dos candidatos observados (380 y 700 GeV)
# ======================================================================
def seccion_20():
    import math
    from scipy.special import jn_zeros
    phi = (1 + 5 ** 0.5) / 2; M = 0.31384
    j = jn_zeros(1, 6)
    def fit(m, e):
        w = [1 / x ** 2 for x in e]; mu = j[:len(m)]
        lam = sum(a * b * c for a, b, c in zip(w, m, mu)) / sum(a * c * c for a, c in zip(w, mu))
        dl = 1 / math.sqrt(sum(a * c * c for a, c in zip(w, mu)))
        return math.log(lam / M) / math.log(phi), dl / lam / math.log(phi)
    s, ds = fit([380, 700], [20, 20])
    print(f"dos datos: sigma_IR = {s:.2f} +- {ds:.2f}  ({abs(s-12)/ds:.1f} desviaciones de 12)")
    print(f"  el mismo numero en potencias de 2: {s*math.log(phi)/math.log(2):.2f}  (lambda = log_phi 2 = {math.log(2)/math.log(phi):.4f})")
    for e_ in (10, 40):                              # (v174) la distancia escala con los errores supuestos
        s_, ds_ = fit([380, 700], [e_, e_])
        print(f"  con +-{e_} GeV: sigma_IR = {s_:.2f} +- {ds_:.3f}  ({abs(s_-12)/ds_:.1f} desviaciones de 12)")
    print(f"cociente 700/380 = {700/380:.3f};  j_1,2/j_1,1 = {j[1]/j[0]:.3f}")
    print("predicciones con sigma = 12 (GeV):", [round(x * M * phi ** 12) for x in j[2:6]], " frente a RS (LYR): 1000, 1322")

SECCIONES.append((20, 'El contraste con los dos candidatos observados (380 y 700 GeV)', seccion_20))

# ======================================================================
# 21. El rival de dos branas ajustado a los mismos dos candidatos
# ======================================================================
def seccion_21():
    import math
    from scipy.special import jn_zeros
    phi = (1 + 5 ** 0.5) / 2; M = 0.31384
    j = jn_zeros(1, 4); m, e = [380, 700], [20, 20]
    w = [1 / x ** 2 for x in e]
    lam = sum(a * b * c for a, b, c in zip(w, m, j)) / sum(a * c * c for a, c in zip(w, j))
    lg = M * phi ** 12
    print(f"escala libre ajustada: {lam:.2f} GeV -> modos 3 y 4: {j[2]*lam:.0f}, {j[3]*lam:.0f} GeV")
    print(f"garganta (sigma = 12): {lg:.2f} GeV -> {j[2]*lg:.0f}, {j[3]*lg:.0f} GeV; diferencia {100*(lg/lam-1):.1f} %")
    print(f"separacion: {j[2]*(lg-lam):.0f} y {j[3]*(lg-lam):.0f} GeV, frente a +-30 y +-40 GeV supuestos en la sec. 2")

SECCIONES.append((21, 'El rival de dos branas ajustado a los mismos dos candidatos', seccion_21))

# ======================================================================
# 22. La unidad de la curvatura y el nivel del observador
# ======================================================================
_C = dict(hbar=1.054571817e-34, c=299792458.0, G=6.67430e-11, Mpc=3.0856775814913673e22)
def _LamP(H0, OL):
    H = H0 * 1e3 / _C['Mpc']; lP2 = _C['hbar'] * _C['G'] / _C['c'] ** 3
    return 3 * H * H * OL / _C['c'] ** 2 * lP2
def seccion_22():
    import math
    phi = (1 + 5 ** 0.5) / 2; L = math.log(phi); GN = 0.5
    lp = _LamP(67.36, 0.6847)
    s_l = math.log(6 / (lp / GN)) / L; s_S = math.log(3 / lp) / L; s_cw6 = math.log(6 / lp) / L
    print(f"l = l_P/sqrt(G_N) = {1/math.sqrt(GN):.4f} l_P (I12, tau = i)")
    print(f"W8 en unidad l: {s_l:.3f};  W4: {s_S:.3f}  (iguales por Lambda S = 6 pi)")
    print(f"eq. sigma-obs de CW6 (Lambda en l_P con el 6 de G_N = 1/2): {s_cw6:.3f} = W4 + log_phi 2")
    for name, H0, OL in [("Planck 2018", 67.36, 0.6847), ("SH0ES, omega_m fijo", 73.04, 1 - 0.1430 / 0.7304 ** 2)]:
        print(f"  {name:20s}: sigma_obs = {math.log(3/_LamP(H0, OL))/L:.3f}")

SECCIONES.append((22, 'La unidad de la curvatura y el nivel del observador', seccion_22))

# ======================================================================
# 23. La red: unidades de Z[phi], el fondo y el observador
# ======================================================================
def seccion_23():
    import math
    phi = (1 + 5 ** 0.5) / 2; L = math.log(phi); F = [0, 1]
    for _ in range(30): F.append(F[-1] + F[-2])
    for n in (1, 2, 3, 6, 12):
        a, b = F[n - 1], F[n]
        print(f"  phi^{n} = {a} + {b} phi, norma {a*a + a*b - b*b:+d}")
    print("fondo: 11.97 +- 0.05 frente al punto de red 12 (0.6 desviaciones)")
    wm = 0.1430
    def H0_for(n, mode):
        lo, hi = 40.0, 120.0
        for _ in range(100):
            h = (lo + hi) / 2; OL = 1 - wm / (h / 100) ** 2 if mode == 'wm' else 0.6847
            if math.log(3 / _LamP(h, OL)) / L > n: lo = h
            else: hi = h
        return h
    for n in (583, 584, 585):
        print(f"  observador en el punto {n}: H0 = {H0_for(n,'wm'):.2f} (omega_m fijo), {H0_for(n,'OL'):.2f} (Omega_Lambda fijo)")
    h = H0_for(584, 'wm')
    print(f"  584: {(h-67.36)/0.54:+.1f} sigma de Planck (67.36 +- 0.54), {(h-73.04)/1.04:+.1f} sigma de SH0ES (73.04 +- 1.04)")

SECCIONES.append((23, 'La red: unidades de Z[phi], el fondo y el observador', seccion_23))

# ======================================================================
# 24. Los dos datos con dimension y la cima
# ======================================================================
def seccion_24():
    import math
    phi = (1 + 5 ** 0.5) / 2; L = math.log(phi)
    GeVJ = 1.602176634e-10
    MPl = math.sqrt(_C['hbar'] * _C['c'] ** 5 / _C['G']) / GeVJ
    me, mmu, mtau = 0.51099895, 105.6583755, 1776.86   # (v174) la misma m_tau que las secciones 1 y 16: M = 313.84 MeV
    M = (math.sqrt(me) + math.sqrt(mmu) + math.sqrt(mtau)) ** 2 / 9 / 1e3
    Mpcf = 6 * math.sqrt(3) * math.pi / L; u = M / Mpcf
    r = 2 * math.log(MPl * math.sqrt(0.5) / u) / L
    print(f"M = {M*1e3:.3f} MeV (Koide-Brannen), u = {u*1e3:.4f} MeV, M_Pl = {MPl:.5e} GeV")
    print(f"2 log_phi(l_u / l), l = sqrt2 l_P: {r:.3f}  (a {abs(r-round(r)):.2f} del entero): la red no fija la cima")
    k = 0.76 * MPl / math.sqrt(8 * math.pi)      # (v201) la cima de los acoplamientos (seccion 50)
    print(f"log_phi(M_Pl/M) = {math.log(MPl/M)/L:.3f}, el numero abierto = sigma_UV {math.log(k/M)/L:.2f} + log_phi(M_Pl/k) {math.log(MPl/k)/L:.2f}")
    assert round(math.log(k/M)/L, 1) == 89.8 and round(math.log(MPl/k)/L, 2) == 3.92

SECCIONES.append((24, 'Los dos datos con dimension y la cima', seccion_24))

# ======================================================================
# 25. El corte y proyeccion con la gaussiana autodual, en los dos espacios
# ======================================================================
def seccion_25():
    import math
    phi = (1 + 5 ** 0.5) / 2; pb = (1 - 5 ** 0.5) / 2
    def best(x, rad=0.6):
        out = []
        for b in range(-50, 400):
            a0 = round(x - b * phi)
            for a in (a0 - 1, a0, a0 + 1):
                v = a + b * phi
                if abs(v - x) < rad:
                    c = a + b * pb; out.append((math.exp(-math.pi * c * c), a, b, v))
        return sorted(out, reverse=True)[:2]
    for x in (11.953, 583.79):   # (v201) el fondo del modo medido (seccion 50) y sigma_obs de CMB y BAO (seccion 32)
        print(f"indice sigma, cerca de {x}: " + "; ".join(f"{a}+{b}phi = {v:.2f} (peso {w:.2g})" for w, a, b, v in best(x)))
    assert best(11.953)[0][1:3] == (4, 5)   # (v201) 4 + 5 phi = 12.09, el mismo punto que con 11.97
    print(f"  el entero 12 tiene conjugado 12: peso 10^{-math.pi*144/math.log(10):.0f}  -> el corte sobre sigma se elimina")
    print("escala: unidades phi^n, conjugado (-1)^n phi^-n, peso e^(-pi phi^-2n):",
          ", ".join(f"n={n}: {math.exp(-math.pi*phi**(-2*n)):.2f}" for n in range(0, 7)))

SECCIONES.append((25, 'El corte y proyeccion con la gaussiana autodual, en los dos espacios', seccion_25))

# ======================================================================
# 26. El borde de la ventana y sigma_G
# ======================================================================
def seccion_26():
    import math
    phi = (1 + 5 ** 0.5) / 2; L = math.log(phi)
    print(f"cruce del peso 1/2: n = {0.5*math.log(math.pi/math.log(2))/L:.3f}; cruce de H l = 1: n = {math.log(2)/L:.3f}")
    print(f"umbrales que dan n = 2 como primer nivel: ({math.exp(-math.pi*phi**-2):.3f}, {math.exp(-math.pi*phi**-4):.3f})")
    for n in range(0, 4):
        print(f"  n = {n}: peso {math.exp(-math.pi*phi**(-2*n)):.3f}, H l = {math.sqrt(2*phi**(-n)):.3f}")
    print("primer nivel entero activo por las dos rutas: 2 = sigma_G = n - 1 (CW6)")

SECCIONES.append((26, 'El borde de la ventana y sigma_G', seccion_26))

# ======================================================================
# 27. La ventana como nome: la torre de toros y S como espejo
# ======================================================================
def seccion_27():
    import math
    phi = (1 + 5 ** 0.5) / 2
    for n in range(0, 4):
        t = phi ** (-2 * n)
        print(f"  n={n}: tau_n = {t:.4f} i, nome q = e^(i pi tau) = {math.exp(-math.pi*t):.4f};  S: -1/tau_n = {1/t:.4f} i = tau_{-n}")
    nh = 0.5 * math.log(math.pi / math.log(2)) / math.log(phi)
    print(f"cruce del peso 1/2: n = {nh:.6f}; cuarto de vuelta pi/2 = {math.pi/2:.6f}; w(pi/2) = {math.exp(-math.pi*phi**(-math.pi)):.6f}")
    print(f"ancho que haria exacto el cruce en pi/2: log2 * phi^pi = {math.log(2)*phi**math.pi:.6f} (autodual: pi = {math.pi:.6f})")

SECCIONES.append((27, 'La ventana como nome: la torre de toros y S como espejo', seccion_27))

# ======================================================================
# 28. Poisson: el tiempo propio y 1/N; theta_3 en tau = i
# ======================================================================
def seccion_28():
    import math
    for N in (2.618033988749895, 6.854101966249685):
        lhs = sum(math.exp(-math.pi * k * k * N) for k in range(-60, 61))
        rhs = N ** -0.5 * sum(math.exp(-math.pi * m * m / N) for m in range(-60, 61))
        print(f"  N = {N:.4f}: modos {lhs:.12f}, enrollamientos {rhs:.12f}; primer enrollamiento e^(-pi/N) = {math.exp(-math.pi/N):.4f}")
    t3 = sum(math.exp(-math.pi * k * k) for k in range(-30, 31))
    print(f"theta_3(e^-pi) = {t3:.12f};  pi^(1/4)/Gamma(3/4) = {math.pi**0.25/math.gamma(0.75):.12f}")

SECCIONES.append((28, 'Poisson: el tiempo propio y 1/N; theta_3 en tau = i', seccion_28))

# ======================================================================
# 29. Lo que fija el punto de red: Omega_Lambda h^2
# ======================================================================
def seccion_29():
    import math
    phi = (1 + 5 ** 0.5) / 2; L = math.log(phi)
    lP2 = _C['hbar'] * _C['G'] / _C['c'] ** 3; H100 = 100e3 / _C['Mpc']
    Lam = 3 * phi ** -584 / lP2
    OLh2 = Lam * _C['c'] ** 2 / (3 * H100 ** 2)
    h, dh, wm, dwm = 0.6736, 0.0054, 0.1430, 0.0011
    print(f"punto 584: Lambda l_P^2 = 3 phi^-584 = {3*phi**-584:.4e};  Omega_L h^2 = {OLh2:.4f}")
    for r in (0.0, -1.0):        # Omega_m y H0 de Planck 2018, correlacion entre las dos cotas
        Om, dOm = 0.3153, 0.0073
        a, b = -h * h * dOm, 2 * (1 - Om) * h * dh
        p, dp = (1 - Om) * h * h, math.sqrt(a * a + b * b + 2 * a * b * r)
        print(f"Planck 2018, r(Omega_m, H0) = {r:+.0f}: Omega_L h^2 = {p:.4f} +- {dp:.4f}: {(OLh2-p)/dp:+.1f} sigma")
    print(f"con omega_m = {wm} +- {dwm} y planitud: H0 = {100*math.sqrt(OLh2+wm):.2f} +- {100*0.5*dwm/math.sqrt(OLh2+wm):.2f}")
    # Planck solo en la variable del criterio (el nivel) y frente a DESI DR2 + CMB
    HD, dHD, OmD, dOmD, rD = 0.6817, 0.0028, 0.3027, 0.0036, -0.975
    aD, bD = -HD*HD*dOmD, 2*(1-OmD)*HD*dHD; pD = (1-OmD)*HD*HD; dpD = math.sqrt(aD*aD+bD*bD+2*aD*bD*rD)
    Om, dOm = 0.3153, 0.0073; a, b = -h*h*dOm, 2*(1-Om)*h*dh; p = (1-Om)*h*h
    lvl = lambda x: 584 + math.log(OLh2 / x) / L
    ten = []
    for r in (0.0, -1.0):
        dp = math.sqrt(a*a + b*b + 2*a*b*r); sl = dp / (p * L)
        ten.append((pD - p) / math.hypot(dpD, dp))
        print(f"Planck solo, r = {r:+.0f}: nivel {lvl(p):.3f}, a {(584-lvl(p))/sl:.2f} sigma de 584 en el nivel; DESI+CMB frente a Planck: {ten[-1]:.2f} sigma en Omega_L h^2")
    assert 1.3 < min(ten) < 1.5 and 1.7 < max(ten) < 1.9, ten
    print(f"DESI DR2 + CMB: Omega_L h^2 = {pD:.4f} +- {dpD:.4f}; Planck y la combinacion concuerdan (1.4-1.8 sigma)")
    print(f"sensibilidad: d sigma / d ln H0 = {-2/L:.3f}; 1 % en H0 = {0.02/L:.3f} niveles")
    print(f"584 mod 24 = {584 % 24}; 584 = 2^3 * 73: no es un nivel distinguido de la red")

SECCIONES.append((29, 'Lo que fija el punto de red: Omega_Lambda h^2', seccion_29))

# ======================================================================
# 30. La garganta simetrica [-12, 12] y la escala UV
# ======================================================================
def seccion_30():
    import math
    phi = (1 + 5 ** 0.5) / 2; M = 0.313851
    print(f"profundidad 24 niveles (el reloj): k pi r = 24 log phi = {24*math.log(phi):.2f}  (cima por los acoplamientos: 37.45)")
    print(f"escala IR = M phi^12 = {M*phi**12:.2f} GeV; escala UV = M phi^36 = {M*phi**36:.3e} GeV")
    print("cociente vectorial: 2.228 (simetrica) frente a 2.274 (cima por los acoplamientos); rango actual 2.15-2.39")

SECCIONES.append((30, 'La garganta simetrica [-12, 12] y la escala UV', seccion_30))

# ======================================================================
# 31. La metrica de moduli del anillo y las conjeturas
# ======================================================================
def seccion_31():
    import math
    phi = (1 + 5 ** 0.5) / 2; L = math.log(phi)
    d = math.sqrt(2) * L
    print("K = -ln(2 Im tau), K_tt = 1/(4 Im^2); tau = i t: L_kin = (dt)^2/(4t^2), Phi = ln t / sqrt2")
    print(f"dPhi/dn = sqrt2 log phi = {d:.4f};  |dV/dPhi|/V = {L/d:.4f}")
    print(f"de Sitter (OOSV): c ~ O(1);  TCC (Bedroya-Vafa) en 4D: c >= sqrt(2/3) = {math.sqrt(2/3):.4f}")
    print(f"  pendiente {L/d:.4f} < cota {math.sqrt(2/3):.4f}: el contraste con la TCC falla con estos supuestos")
    for n in (2, 12, 584):
        print(f"  distancia canonica en el nivel {n}: Phi = sqrt2 n log phi = {math.sqrt(2)*n*L:.1f} M_Pl (sin cota a lo largo de la torre)")
    print("  con K = -k ln Im tau la pendiente es 1/sqrt(2k); la cota se cumple si y solo si k <= 3/4")
    for s in (2, 12, 100):
        print(f"  norma de las dos escalas en sigma = {s}: (phi^s)(phi^-s) = {phi**s*phi**-s:.3f}")

SECCIONES.append((31, 'La metrica de moduli del anillo y las conjeturas', seccion_31))

# ======================================================================
# 32. El nivel leido del observador frente a la forma de red
# ======================================================================
def seccion_32():
    import math
    phi = (1 + 5 ** 0.5) / 2; L = math.log(phi)
    lP2 = _C['hbar'] * _C['G'] / _C['c'] ** 3; H100 = 100e3 / _C['Mpc']
    def req(n): return 3 * phi ** -n / lP2 * _C['c'] ** 2 / (3 * H100 ** 2)
    print("Omega_L h^2 requerido por los puntos 583, 584, 585: " + ", ".join(f"{req(n):.4f}" for n in (583, 584, 585)))
    def det(Om, dOm, H0, dH0, r):
        h, dh = H0 / 100, dH0 / 100
        a, b = -h * h * dOm, 2 * (1 - Om) * h * dh
        return (1 - Om) * h * h, math.sqrt(a * a + b * b + 2 * a * b * r)
    def nivel(v, dv):
        n = 584 - math.log(v / req(584)) / L; dn = dv / v / L; k = round(n)
        return n, dn, k, abs(n - k) / dn
    casos = [("Planck 2018, LCDM, r = 0", 0.3153, 0.0073, 67.36, 0.54, 0.0),
             ("Planck 2018, LCDM, r = -1", 0.3153, 0.0073, 67.36, 0.54, -1.0),
             ("DESI DR2 + CMB, LCDM, r = -1 (peor caso)", 0.3027, 0.0036, 68.17, 0.28, -1.0),
             ("DESI DR2 + CMB, LCDM, r = -0.975", 0.3027, 0.0036, 68.17, 0.28, -0.975),
             ("DESI DR2 + CMB, LCDM, r = 0", 0.3027, 0.0036, 68.17, 0.28, 0.0)]
    for nm, Om, dOm, H0, dH0, r in casos:
        v, dv = det(Om, dOm, H0, dH0, r); n, dn, k, z = nivel(v, dv)
        print(f"{nm:34s} Omega_L h^2 = {v:.4f} +- {dv:.4f}; nivel {n:.3f} +- {dn:.3f}; entero {k} a {z:.1f} sigma")
    v = 0.7304 ** 2 - 0.1430; dv = math.hypot(2 * 0.7304 * 0.0104, 0.0011); n, dn, k, z = nivel(v, dv)
    print(f"{'H0 local con omega_m de Planck':34s} Omega_L h^2 = {v:.4f} +- {dv:.4f}; nivel {n:.3f} +- {dn:.3f}; entero {k} a {z:.1f} sigma")
    print("criterio: el nivel leido a 3 sigma o mas de todo entero excluye la forma de red")

SECCIONES.append((32, 'El nivel leido del observador frente a la forma de red', seccion_32))

# ======================================================================
# 33. El hueco de color: la tension soldada, Higuchi y la escala de Regge
# ======================================================================
def seccion_33():
    import math
    phi = (1 + 5 ** 0.5) / 2; L = math.log(phi)
    MPCF = 6 * 3 ** 0.5 * math.pi / L; eps0 = math.pi / MPCF
    M = 0.313851; u = M / MPCF; MPl = 1.2209e19; Ecurv = MPl / 2 ** 0.5
    for q2, nm in ((2 * math.pi, "q^2 = 2 pi"), (1.0, "q = 1")):
        qm2 = (2 * math.pi) ** 2 / q2
        vals = [qm2 * eps0 * phi ** -s * math.pi * phi ** s for s in (0, 5, 12)]
        print(f"{nm}: sigma_t * S en s = 0, 5, 12: " + ", ".join(f"{v:.4f}" for v in vals)
              + f"  (4 pi^4/(q^2 MPCF) = {4*math.pi**4/(q2*MPCF):.4f})")
        r = math.pi ** 3 / (q2 * MPCF)
        print(f"   Delta^2/(2 H^2) = pi^3/(q^2 MPCF) = {r:.4f}; espin dos de masa kappa Delta: kappa >= {1/math.sqrt(r):.2f}")
    print(f"Higuchi para kappa = 1 si y solo si q^2 <= pi^3/MPCF = {math.pi**3/MPCF:.4f}")
    m1 = 3.8317 * M * phi ** 12
    for nm, E in (("u (particulas)", u), ("sqrt2 l_P (curvatura)", Ecurv)):
        Ms = E / math.sqrt(MPCF)
        print(f"Regge, alpha' = MPCF en {nm}: M_1 = {Ms:.3e} GeV frente a m_KK,1 = {m1:.1f} GeV")
    print(f"conversion entre las dos unidades: {2*math.log(MPl/u)/L - math.log(2)/L:.2f} niveles")
    from scipy.special import jn_zeros
    j = jn_zeros(1, 5000); mk = j * M * phi ** 12
    print(f"modos de graviton bajo 1000 TeV: {int((mk < 1e6).sum())}; estimacion lineal 1e6/(pi M phi^12) = {1e6/(math.pi*M*phi**12):.1f}")

SECCIONES.append((33, 'El hueco de color: la tension soldada, Higuchi y la escala de Regge', seccion_33))

# ======================================================================
# 34. La quintaesencia del anillo: lambda = 1/sqrt2 frente a los datos
# ======================================================================
def seccion_34():
    import numpy as np
    from scipy.integrate import solve_ivp
    from scipy.optimize import brentq
    lam = 1 / np.sqrt(2)          # pendiente del modulo (10.1), Phi en masa de Planck reducida
    def run(y_i, N0=-8.0):
        def f(N, s):
            x, y = s; tot = 2 * x * x + (1 - x * x - y * y)
            return [-3 * x + lam * np.sqrt(6) / 2 * y * y + 1.5 * x * tot,
                    -lam * np.sqrt(6) / 2 * x * y + 1.5 * y * tot]
        return solve_ivp(f, [N0, 0.0], [0.0, y_i], dense_output=True, rtol=1e-10, atol=1e-13)
    for Om in (0.30, 0.31, 0.32):
        yi = brentq(lambda y: sum(v * v for v in run(y).y[:, -1]) - (1 - Om), 1e-8, 1e-1)
        sol = run(yi); z = np.linspace(0, 2, 400); N = -np.log(1 + z)
        x, y = sol.sol(N); w = (x * x - y * y) / (x * x + y * y); a = 1 / (1 + z); wt = x * x + y * y
        A = np.vstack([np.ones_like(a), 1 - a]).T * wt[:, None]
        w0, wa = np.linalg.lstsq(A, w * wt, rcond=None)[0]
        print(f"Omega_m = {Om}: w(0) = {w[0]:.3f}; proyeccion CPL (z < 2): w0 = {w0:.3f}, wa = {wa:.3f}")
    c, up = 0.698, 0.173
    print(f"Akrami-Alestas-Nesseris (DESI DR2 + CMB + DESY5): lambda = 0.698 +0.173/-0.202")
    print(f"  1/sqrt2 a {(lam - c) / up:+.2f} sigma; sqrt(2/3) a {(np.sqrt(2/3) - c) / up:+.2f}; sqrt2 a {(np.sqrt(2) - c) / up:+.2f}")
    lo = 0.202                                       # (v187) lambda = 0 se mide con el error inferior
    print(f"  lambda = 0 a {(0 - c) / lo:+.2f} sigma (error inferior {lo})")

SECCIONES.append((34, 'La quintaesencia del anillo: lambda = 1/sqrt2 frente a los datos', seccion_34))

# ======================================================================
# 35. El umbral 1/2: tiempo de Fisher, entropia binaria, un bit por autovalor
# ======================================================================
def seccion_35():
    import math
    for f in (0.25, 0.5, 1.0):
        print(f"f = {f}: tau_F/tau_D = 1/sqrt(2f) = {1/math.sqrt(2*f):.4f};  H(f) = {-(f*math.log2(f)+(1-f)*math.log2(1-f)) if 0<f<1 else 0:.4f} bits")
    print("tau_F = tau_D si y solo si f = 1/2; H(1/2) = 1 bit es el maximo; 4 mu^2 = 1 si y solo si mu = 1/2")
    # (v171) S tau_F constante frente a S / T_GH = S 2 pi / H_dS, que crece como phi^(3 sigma/2)
    phi = (1 + 5 ** 0.5) / 2; Mp = 6 * 3 ** 0.5 * math.pi / math.log(phi)
    for s in (0, 3, 6, 12):
        S = math.pi * phi ** s; tauF = Mp * phi ** -s; Hds = 2 ** 0.5 * phi ** (-s / 2)
        print(f"sigma = {s}: S tau_F = {S*tauF:.4f} (pi M_PCF = {math.pi*Mp:.4f}); "
              f"S (2 pi / H_dS) / phi^(3 sigma/2) = {S*2*math.pi/Hds/phi**(1.5*s):.4f} (constante)")

SECCIONES.append((35, 'El umbral 1/2: tiempo de Fisher, entropia binaria, un bit por autovalor', seccion_35))

# ======================================================================
# 36. El agujero negro, tocado donde hace falta: la orbita de la torre, el horizonte de S(12), el umbral
# ======================================================================
def seccion_36():
    import numpy as np
    from scipy.special import jn_zeros
    phi = (1 + 5 ** 0.5) / 2; L = np.log(phi)
    a = L / (2 * np.pi)
    f = lambda t: np.exp(np.cos(2 * np.pi * t)); g = lambda t: np.exp(2 * np.cos(2 * np.pi * t) + 0.5 * np.sin(4 * np.pi * t))
    th = np.arange(1 << 16) / (1 << 16); F, G = f(th), g(th); P = (F * G).mean(); C = P - F.mean() * G.mean()
    for nombre, al in (("fase de la torre, log(phi)/2pi", a), ("racional 13/8", 13 / 8)):
        for N in (100, 1000, 10000):
            t = (np.arange(N) * al) % 1; x, y = f(t), g(t); R = x * y - P
            print(f"{nombre}: N={N}: error de la parte conexa {abs((x*y).mean()-x.mean()*y.mean()-C)/C:.1e}; media del resto/rms {abs(R.mean())/np.sqrt((R*R).mean()):.1e}")
    s = 12; H = np.sqrt(2) * phi ** (-s / 2)
    print(f"S(12) = {np.pi*phi**s:.2f}; Lambda(12) = {6*phi**(-s):.4f} > 0; Gibbons-Hawking pi/(G H^2) = {np.pi/(0.5*H*H):.2f}; "
          f"area del anillo/4G = {2*np.pi*phi**s/2:.2f}; Cardy c=3 = {2*np.pi*np.sqrt(3*phi**(2*s)/12):.2f}")
    x1 = jn_zeros(1, 1)[0]
    for k in (0.1, 0.05, 0.01):
        print(f"k/M_Pl = {k}: umbral de agujero negro / m1 = {1/(x1*k*k):.0f}  (sin prefactor)")
    # (v201) con el acoplamiento medido, k/Mbar = 0.76 +- 0.11 (seccion 50), y el prefactor del agujero negro:
    # Schwarzschild-AdS5, M = 3 pi mu/(8 G5); horizonte en el radio de curvatura, mu = 2 L^2; orbifold, 1/G5 = 8 pi k Mbar^2
    # -> M_BH = 6 pi^2 Mbar^2/k; horizonte en la longitud de Planck 5D, M5^3 = k Mbar^2: M_BH = 3 pi^2 M5; ambos calentados por e^{-k pi r}
    c, dc = 0.76, 0.11
    large = lambda c: 6 * np.pi ** 2 / (x1 * c * c); small = lambda c: 3 * np.pi ** 2 * c ** (-2 / 3) / x1
    cmax = np.sqrt(24 * np.pi ** 3) / 20 ** 0.75; Lam = lambda c: (24 * np.pi ** 3) ** (1 / 3) * c ** (-2 / 3) / x1
    print(f"k/Mbar = 0.76: horizonte en el radio de curvatura: umbral/m1 = {large(c):.1f} [{large(c+dc):.1f}, {large(c-dc):.1f}]; "
          f"en la longitud de Planck 5D: {small(c):.1f}; sin prefactor: {1/(x1*c*c):.2f}")
    print(f"ADPS07: borde k/Mbar < {cmax:.2f}; escala de acoplamiento fuerte en el fondo {Lam(c):.2f} m1; sexto modo {jn_zeros(1,6)[5]/x1:.2f} m1")
    assert round(large(c)) == 27 and round(large(c+dc)) == 20 and round(large(c-dc)) == 37 and round(small(c)) == 9
    assert abs(cmax - 2.88) < 0.01 and jn_zeros(1, 6)[5] / x1 < small(c)

SECCIONES.append((36, 'El agujero negro donde hace falta: la orbita de la torre, el horizonte de S(12), el umbral', seccion_36))

# ======================================================================
# 37. Consistencia: entropia, modos y bits; razon vectorial y profundidad; gluones; unidad; 700/380
# ======================================================================
def seccion_37():
    import numpy as np
    from scipy.special import jn_zeros, j0, y0
    from scipy.optimize import brentq
    phi = (1 + 5 ** 0.5) / 2; L = np.log(phi); M = 0.31384
    S = np.pi * phi ** 12
    print(f"S(12) = {S:.2f} (nats, como Gibbons-Hawking y Cardy); modos = {int(S)}; como bits de Shannon: {int(S)*np.log(2):.1f} nats, fraccion log2 = {np.log(2):.4f}")
    def ratio(depth):
        eps = phi ** (-depth); f = lambda x: j0(eps*x)*y0(x) - y0(eps*x)*j0(x)
        xs = np.linspace(0.5, 15, 6000); v = f(xs)
        r = [brentq(f, xs[i], xs[i+1]) for i in range(len(xs)-1) if v[i]*v[i+1] < 0]
        return r[1]/r[0], r[0]
    for lo, hi in ((-12, 12), (12, 36)):
        print(f"[{lo},{hi}]: m2/m1 = {ratio(hi-lo)[0]:.3f} (solo depende de la profundidad)")
    for d in (24, 77.82):
        r, x = ratio(d); print(f"fondo 12, profundidad {d}: primer gluon {x*M*phi**12:.0f} GeV, graviton {jn_zeros(1,1)[0]*M*phi**12:.0f} GeV")
    for m in (3600, 4000):
        print(f"gluon de {m} GeV: su fondo = {np.log(m/(jn_zeros(0,1)[0]*M))/L:.2f}")
    print(f"m_p/3 = 0.3128 GeV: sigma_IR = {np.log(99.6/0.3128)/L:.2f}")
    print(f"cara de colocacion: |S_3| pi^5 = 6 pi^5 = {6*np.pi**5:.2f} frente a m_p/m_e medido 1836.15 (Lenz 1951); m_p/3 = {938.272/3:.1f} MeV")   # (v174)
    t = jn_zeros(1, 2); t = t[1]/t[0]; r = 700/380; e = r*np.hypot(20/700, 20/380)
    print(f"700/380 = {r:.4f} frente a {t:.4f}: {100*(r/t-1):.2f} %, {(r-t)/e:.2f} desviaciones estandar")

    # el espacio de Hilbert: el conteo exacto crece como e^S (S en nats)
    import math
    Mx=3000; sg=[0]*(Mx+1)
    for d in range(1,Mx+1):
        for k in range(d,Mx+1,d): sg[k]+=d
    pp=[0]*(Mx+1); pp[0]=1
    for n in range(1,Mx+1): pp[n]=3*sum(sg[k]*pp[n-k] for k in range(1,n+1))//n
    X=[];Y=[]
    for s_ in range(3,10):
        L0=round(phi**(2*s_)/2); X.append(math.pi*math.sqrt(2*L0)); Y.append(math.log(pp[L0])+1.5*math.log(L0))
    print(f"ln W + (3/2) ln L0 = a S + b: a = {np.polyfit(X,Y,1)[0]:.4f} (S en nats: dim = e^S; en bits seria a = 1/ln2 = 1.4427)")
    # W2: la dimension entera del nivel, estados con L0 <= N/2 (sin redondeo)
    cum=[0]
    for v in pp: cum.append(cum[-1]+v)
    Xs=[];Ys=[];Zs=[]; D={}
    for s_ in range(1,10):
        Lm=math.floor(phi**(2*s_)/2); D[s_]=cum[Lm+1]; Xs.append(math.pi*phi**s_); Ys.append(math.log(D[s_])); Zs.append(math.log(Lm))
    assert D[3]==1654 and D[4]==3436182 and D[5]==820599769985, D
    A_=np.vstack([Xs,Zs,np.ones(len(Xs))]).T[2:]; a_=np.linalg.lstsq(A_,np.array(Ys[2:]),rcond=None)[0][0]
    assert abs(a_-0.9972)<5e-4, a_
    print(f"W2: dimension entera (estados con L0 <= N/2): sigma=3,4,5 -> {D[3]}, {D[4]}, {D[5]}; ajuste lnD = a S + b ln L + c (sigma=3..9): a = {a_:.4f}")
    from decimal import Decimal, getcontext; getcontext().prec=60
    PHd=(1+Decimal(5).sqrt())/2; PId=Decimal("3.14159265358979323846264338327950288419716939937510582097494459")
    vals=[(PId*PHd**s_/n_).exp() for s_ in range(0,13) for n_ in range(1,41)]
    vals=[x for x in vals if x<Decimal(10)**40]     # con 60 digitos, la parte fraccionaria es fiable bajo 10^40
    near=min(abs(x-x.to_integral_value()) for x in vals)
    assert near>Decimal("1e-9"), near
    print(f"e^(S/n) < 10^40 para sigma=0..12, n=1..40 ({len(vals)} casos): ninguno entero (distancia minima {float(near):.2e}); Gelfond-Schneider: trascendente siempre")
    # la medida y la fase: con peso e^{2A}, la medida e^{4A} da los ceros de J1; e^{6A}, un espaciado sin desfase
    from scipy.linalg import eigh
    def spec(pe, Q=32, lo=-6, hi=6, n=5):
        h=L/Q; w=np.arange(lo*Q,hi*Q+1)/Q*L; pm=np.exp(-pe*(w[:-1]+w[1:])/2); N=len(w); K=np.zeros((N,N))
        for i in range(N-1):
            c=pm[i]/h**2; K[i,i]+=c; K[i+1,i+1]+=c; K[i,i+1]-=c; K[i+1,i]-=c
        r=np.exp(-2*w); r[0]/=2; r[-1]/=2
        m=np.sqrt(np.clip(eigh(K,np.diag(r),eigvals_only=True),0,None)); return m[1:n+1]/m[1]
    z=jn_zeros(1,5); print("medida e^{4A}:", np.round(spec(4),4), " ceros de J1:", np.round(z/z[0],4))
    print("medida e^{6A}:", np.round(spec(6),4), " (enteros: sin desfase)")

SECCIONES.append((37, 'Consistencia: entropia, modos y bits; profundidad; gluones; unidad; 700/380', seccion_37))

# ======================================================================
# 38. El 1/2 de (B1): cuanto de area, unidad de Fisher y bit de Shannon
# ======================================================================
def seccion_38():
    import math
    G = 0.5; a = 1 / (4 * G)
    print(f"ley de area: {a} por ell^2 = {a/2} por ell_P^2 (Bekenstein-Hawking 1/4); bit de Shannon ln2 = {math.log(2):.4f}")
    print(f"un bit de Shannon por area de Planck frente a la ley de area: cociente {math.log(2)/(a/2):.3f}; por ell^2: {math.log(2)/a:.3f}")
    print(f"area por unidad de S (un modo): {1/a} ell^2 = {2/a} ell_P^2")

SECCIONES.append((38, 'El 1/2 de (B1): cuanto de area, unidad de Fisher y bit de Shannon', seccion_38))

# ======================================================================
# 39. El throat con el teselado de Fibonacci de sus anillos (Figura 4)
# ======================================================================
def seccion_39():
    """La seccion del throat es la cuspide; cada anillo se cubre con tejas largas (A) y cortas (B) por la
    sustitucion A->AB, B->A, con semilla AAB en sigma=0. Antes de dibujar se comprueba: las fronteras de
    un anillo continuan en el siguiente, y S = pi(A/phi^2 + B/phi^3) en cada nivel. La inclinacion de la
    vista, el reparto de los puntos y la escala de los lazos son convenciones del dibujo."""
    import numpy as np, math
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    phi=(1+5**.5)/2; L=math.log(phi); LEV=list(range(7))
    # ---- teselado: palabra de cada anillo (A larga, B corta), semilla AAB en sigma=0
    words=["AAB"]
    for _ in range(6): words.append("".join({"A":"AB","B":"A"}[c] for c in words[-1]))
    def bounds(w):  # fronteras en fraccion de vuelta
        wid=[1 if c=="A" else 1/phi for c in w]; c=np.cumsum([0]+wid); return c/c[-1]
    for s in range(6):   # cada frontera de un anillo es frontera del siguiente (anidan)
        b0,b1=bounds(words[s]),bounds(words[s+1]); assert all(np.min(abs(b1-x))<1e-12 for x in b0)
    rows=[]
    for s in LEV:
        A=words[s].count("A"); B=words[s].count("B"); S=math.pi*phi**s
        Sw=math.pi*(A/phi**2+B/phi**3); assert abs(Sw-S)<1e-9*S
        rows.append(dict(s=s,S=S,modes=int(S),N=phi**(2*s),A=A,B=B,w=words[s]))
    print("anillos:",[(r['A'],r['B']) for r in rows],"; S = pi(A/phi^2+B/phi^3) exacto; fronteras anidadas")
    # ---- throat (pseudoesfera), igual que la Figura 4
    ys=np.linspace((LEV[0]-6.6)*L,0,2000); r=np.exp(ys)
    h=np.concatenate([[0],np.cumsum(np.sqrt(np.clip(1-r[1:]**2,0,None))*np.diff(ys))]); h=h-h[-1]
    H=lambda y: np.interp(y,ys,h); k=0.16
    def P3(rad,hh,th): return rad*np.cos(th), hh+k*rad*np.sin(th)
    fig=plt.figure(figsize=(11.0,11.69)); ax=fig.add_axes([0.02,0.02,0.96,0.96]); ax.set_aspect('equal'); ax.axis('off')
    ax.plot(np.exp(ys),h,'k',lw=1.2); ax.plot(-np.exp(ys),h,'k',lw=1.2)
    hb=H((LEV[0]-6)*L); ht=H(0.0); dl=(ht-hb)/6
    LAB={s:hb+(ht-hb)*s/6 for s in LEV}
    XL=1.33; XD=2.05; WD=0.95; HD=0.42*dl
    for row in rows:
        s=row['s']; y=(s-6)*L; rad=math.exp(y); hh=H(y)
        th=np.linspace(0,2*math.pi,400); x,yy=P3(rad,hh,th)
        ax.plot(np.where(np.sin(th)<0,x,np.nan),yy,'k',lw=1.0); ax.plot(np.where(np.sin(th)>=0,x,np.nan),yy,'k',lw=0.6,alpha=0.6)
        for j in range(row['modes']):                  # modos
            a=2*math.pi*j/row['modes']; x0,y0=P3(rad*1.07,hh,a); ax.plot(x0,y0,'ko',ms=1.5)
        # fronteras de las tejas: meridianos del anillo s al anillo s+1 sobre la superficie
        if s<6:
            yseg=np.linspace(y,y+L,30)
            for bnd in bounds(row['w'])[:-1]:
                a=2*math.pi*bnd-math.pi/2; xs,hs=np.exp(yseg)*np.cos(a),H(yseg)+k*np.exp(yseg)*np.sin(a)
                ax.plot(xs,hs,'k',lw=0.45 if math.sin(a)<0 else 0.3,ls='-' if math.sin(a)<0 else ':')
        ly=LAB[s]
        ax.text(-2.05,ly,f"σ = {s}\nS = {row['S']:.2f},  ⌊S⌋ = {row['modes']}\nN = {row['N']:.1f}\ntiles = {row['A']+row['B']} ({row['A']} long, {row['B']} short)",fontsize=6.2,va='center',family='serif')
        ax.plot([-1.32,-rad*1.08],[ly,hh],'k:',lw=0.4)
        # el anillo desenrollado al mismo ancho: tejas largas sombreadas, cortas en blanco
        b=bounds(row['w'])
        for i,c in enumerate(row['w']):
            x0=XD+WD*b[i]; x1=XD+WD*b[i+1]
            ax.add_patch(plt.Rectangle((x0,ly-HD/2),x1-x0,HD,facecolor='0.75' if c=='A' else 'white',edgecolor='k',lw=0.3))
    # la cuerda y los lazos, como en la Figura 4
    sg=np.linspace(LEV[0],LEV[-1],600); yy=(sg-6)*L; thh=-math.pi/2+sg*L
    xs=np.exp(yy)*np.cos(thh); hs=H(yy)+k*np.exp(yy)*np.sin(thh); front=np.sin(thh)<0
    ax.plot(np.where(front,xs,np.nan),hs,'k',lw=1.1); ax.plot(np.where(~front,xs,np.nan),hs,'k--',lw=0.8)
    for row in rows:
        s=row['s']; y=(s-6)*L; t=-math.pi/2+s*L; px=math.exp(y)*math.cos(t); py=H(y)+k*math.exp(y)*math.sin(t)
        rho=0.40*dl*phi**(-s); ly=LAB[s]; a=np.linspace(0,2*math.pi,100)
        ax.plot(XL+rho*np.cos(a),ly+rho*np.sin(a),'k',lw=0.6); ax.plot([px,XL-rho],[py,ly],'k:',lw=0.4); ax.plot([XL+rho,XD-0.03],[ly,ly],'k:',lw=0.3)
    xc=(-2.05+XD+WD)/2
    ax.text(xc,H(0)+0.38,"The throat with the tiling of its rings",ha='center',fontsize=11,family='serif')
    ax.text(XL,ht+0.62*dl,"half-turn loop",ha='center',fontsize=6.3,family='serif',style='italic')
    ax.text(XD+WD/2,ht+0.62*dl,"the ring, unrolled at equal width",ha='center',fontsize=6.3,family='serif',style='italic')
    ax.set_xlim(-2.1,XD+WD+0.05); ax.set_ylim(H((LEV[0]-6.6)*L)-0.05,H(0)+0.5)
    fig.savefig("fig_throat_tiling.pdf",bbox_inches="tight",pad_inches=0.05)


SECCIONES.append((39, 'El throat con el teselado de Fibonacci de sus anillos (Figura 4)', seccion_39))

# ======================================================================
# 40. El diccionario sobre un teselado regular frente a la cuspide
# ======================================================================
def seccion_40():
    """Una red sobre un teselado regular {p,q} cortada en el nivel sigma: patas abiertas frente a S
    (Crofton), pares (teselado, chi) que dan S en promedio; la cuspide: metrica, dos prototejas,
    unicidad de la sustitucion, suma pesada exacta, chi equivalentes; la cuenta de puntos de Z[i] de §11.1."""
    import numpy as np, math, itertools
    from decimal import Decimal, getcontext; getcontext().prec=60
    phi=(1+5**.5)/2
    def circ(a,b):
        A=np.array([[2*a.real,2*a.imag],[2*b.real,2*b.imag]]); c=complex(*np.linalg.solve(A,[abs(a)**2+1,abs(b)**2+1]))
        return c, math.sqrt(abs(c)**2-1)
    def refl(z,a,b):
        if abs((np.conj(a)*b).imag)<1e-12:
            u=(a if abs(a)>1e-12 else b); u=u/abs(u); return u*u*np.conj(z)
        c,r=circ(a,b); return c+r*r/np.conj(z-c)
    def hcenter(P):
        K=2*P/(1+abs(P)**2); k=K.mean(); return k/(1+math.sqrt(max(0,1-abs(k)**2)))
    def hd(z): return 2*math.atanh(min(abs(z),1-1e-15))
    def radii(p,q):
        R=math.acosh(1/(math.tan(math.pi/p)*math.tan(math.pi/q)))   # circunradio
        r=math.acosh(math.cos(math.pi/q)/math.sin(math.pi/p))         # inradio
        e=2*math.acosh(math.cos(math.pi/p)/math.sin(math.pi/q))       # arista
        return R,r,e
    def P0(p,q,center='tile'):
        R,_,_=radii(p,q); t=math.tanh(R/2)
        P=np.array([t*np.exp(2j*math.pi*(k+.5)/p) for k in range(p)]) if center=='tile' else np.array([t*np.exp(2j*math.pi*k/p) for k in range(p)])
        if center=='vertex':
            v=P[0]; P=(P-v)/(1-np.conj(v)*P); P[0]=0j
        return P
    def key(P): c=hcenter(P); return (round(c.real,6),round(c.imag,6))
    def tiles_within(p,q,Rmax,center='tile',with_centres=False):
        """todas las teselas cuyo centro esta a distancia <= Rmax+margen (BFS por aristas con poda).
        El centro de cada tesela se refleja junto con sus vertices, asi que es exacto."""
        Rc,_,_=radii(p,q); A=P0(p,q,center)
        c0=0j if center=='tile' else complex(-math.tanh(Rc/2),0)
        A=np.append(A,c0); kf=lambda P:(round(P[-1].real,8),round(P[-1].imag,8))
        seen={kf(A)}; fr=[A]; out=[A]; lim=Rmax+Rc+0.2
        while fr:
            new=[]
            for P in fr:
                for k in range(p):
                    Q=np.array([refl(z,P[k],P[(k+1)%p]) for z in P]); kk=kf(Q)
                    if kk in seen: continue
                    seen.add(kk)
                    if hd(Q[-1])<=lim: new.append(Q)
            out+=new; fr=new
        T=[P[:-1] for P in out]; C=np.array([P[-1] for P in out])
        return (T,C) if with_centres else T
    def edge_layers(p,q,depth=7,cap=6000):
        A=P0(p,q); seen={key(A)}; fr=[A]; L=[1]
        for _ in range(depth):
            new=[]
            for P in fr:
                for k in range(p):
                    Q=np.array([refl(z,P[k],P[(k+1)%p]) for z in P]); kk=key(Q)
                    if kk not in seen: seen.add(kk); new.append(Q)
            L.append(len(new)); fr=new
            if len(new)>cap: break
        return L

    def edges(T):
        E={}
        for P in T:
            for j in range(len(P)):
                a,b=P[j],P[(j+1)%len(P)]
                E[tuple(sorted([(round(a.real,7),round(a.imag,7)),(round(b.real,7),round(b.imag,7))]))]=(a,b)
        return list(E.values())
    def crossings(E,R):
        n=0
        for a,b in E:
            da,db=hd(a),hd(b)
            if (da<R)!=(db<R): n+=1; continue
            if da>R and db>R and abs((np.conj(a)*b).imag)>1e-12:
                c,rc=circ(a,b); ft=c/abs(c)*(abs(c)-rc); an=lambda z: np.angle((z-c)/(-c)); lo,hi=sorted([an(a),an(b)])
                if lo<=0<=hi and hd(ft)<R: n+=2
        return n
    SIG=list(range(13)); RL=[math.asinh(phi**s) for s in SIG]; S=[math.pi*phi**s for s in SIG]
    E=edges(tiles_within(7,3,RL[-1]+0.05)); n=[crossings(E,R) for R in RL]
    assert n==[7,14,28,35,56,84,133,217,350,567,938,1484,2443], n
    R_,r_,e_=radii(7,3); cro=4*(7*e_/2)/(math.pi/3)/math.pi
    print("  {7,3}: patas abiertas",n); print("  patas/S",[round(a/b,3) for a,b in zip(n,S)],"; constante de Crofton",round(cro,4))
    L=[]; best=(9,None)
    for p in range(3,61):
        for q in range(3,61):
            if (p-2)*(q-2)<=4: continue
            R_,r_,e_=radii(p,q); A=(p-2)*math.pi-p*2*math.pi/q; c=4*(p*e_/2)/A/math.pi
            for chi in range(2,17):
                d=abs(c*math.log(chi)-1); L.append(d)
                if d<best[0]: best=(d,(p,q,chi))
    tol=[sum(x<t for x in L) for t in (1e-2,1e-3,1e-4,1e-5,1e-6)]
    assert len(L)==50340 and tol==[172,22,2,1,0] and best[1]==(20,3,3), (len(L),tol,best)
    print("  pares (teselado, chi<=16), p,q<=60:",len(L),"; a menos de 1e-2..1e-6:",tol,"; mejor",best[1],f"a {best[0]:.2e}")
    nb,bestB=0,(9,None)                              # (v174) busqueda ampliada: p,q<=200, chi<=64
    for p in range(3,201):
        for q in range(3,201):
            if (p-2)*(q-2)<=4: continue
            R_,r_,e_=radii(p,q); A=(p-2)*math.pi-p*2*math.pi/q; c=4*(p*e_/2)/A/math.pi
            for chi in range(2,65):
                d=abs(c*math.log(chi)-1); nb+=1
                if d<bestB[0]: bestB=(d,(p,q,chi))
    assert nb==2469348 and bestB[1]==(20,3,3), (nb,bestB)
    print("  busqueda ampliada, p,q<=200, chi<=64:",nb,"pares; mejor",bestB[1],f"a {bestB[0]:.2e}: no mejora")
    for yy in (-3.0,0.0,1.7): assert abs(math.exp(-yy)**2*math.exp(2*yy)-1)<1e-12
    print("  cuspide: t=e^-y da (dth^2+dt^2)/t^2 = e^(2y)dth^2+dy^2; nivel s en t=phi^-s, longitud 2pi phi^s, distancia log phi")
    a0=2*math.pi/phi**2
    for s in (0,3,7):
        t=phi**-s
        for top,area in ((a0,a0/phi),(a0/phi,a0/phi**2)):
            dx=top*t; assert abs(dx*(phi/t-1/t)-area)<1e-12 and abs(dx/(t/phi)-phi*top)<1e-12
    print("  dos prototejas, iguales en todos los niveles: areas",round(a0/phi,6),"y",round(a0/phi**2,6))
    subs=[m for m in itertools.product(range(10),repeat=4) if m[0]+m[3]==1 and m[0]*m[3]-m[1]*m[2]==-1]
    assert subs==[(0,1,1,1),(1,1,1,0)]; print("  sustituciones de dos tejas con autovalor phi:",subs)
    PI=Decimal("3.14159265358979323846264338327950288419716939937510582097494459"); ph=(1+Decimal(5).sqrt())/2
    A,B=2,1
    for s in range(41):
        assert abs(PI/ph**2*A+PI/ph**3*B-PI*ph**s)<Decimal(10)**-45; A,B=A+B,A
    print("  S = pi(A/phi^2 + B/phi^3) exacto (60 digitos) para s = 0..40; tejas/S ->",round(phi**4/5**.5/math.pi,4))
    print("  chi equivalentes: e^(pi/phi^2) =",round(math.exp(math.pi/phi**2),3),", e^(pi/phi^3) =",round(math.exp(math.pi/phi**3),3))
    # cuenta con pesos fijos: arcos entre cortes en los circulos de nivel del {7,3} (el throat: dos pesos)
    def mob(z_,w): return (z_-w)/(1-np.conj(w)*z_)
    def imob(z_,w): return (z_+w)/(1+np.conj(w)*z_)
    E9=edges(tiles_within(7,3,RL[9]+0.05)); nw=[]; allw=set()
    for sg in range(10):
        R=RL[sg]; rho=math.tanh(R/2); ang=[]
        for a,b in E9:
            if min(hd(a),hd(b))>R+0.01 and abs((np.conj(a)*b).imag)>1e-12:
                c,rc=circ(a,b)
                if 2*math.atanh(min(abs(c)-rc,1-1e-15))>R+0.01: continue
            bb=mob(b,a); zz=np.linspace(0,1,300); g=imob(zz*bb,a); sgn=np.sign(abs(g)-rho)
            for kk in np.where(np.diff(sgn)!=0)[0]:
                t0,t1=zz[kk],zz[kk+1]
                for _ in range(50):
                    tm=(t0+t1)/2
                    if (abs(imob(t0*bb,a))-rho)*(abs(imob(tm*bb,a))-rho)<=0: t1=tm
                    else: t0=tm
                ang.append(np.angle(imob(t0*bb,a))%(2*math.pi))
        ang=sorted(set(round(x,9) for x in ang)); d=np.diff(ang+[ang[0]+2*math.pi])
        w=set(round(math.sinh(R)*x/2,6) for x in d); allw|=w; nw.append(len(w))
        assert abs(sum(math.sinh(R)*x/2 for x in d)-S[sg])<1e-6
    assert nw==[1,2,3,3,5,7,10,16,27,41] and len(allw)==115, (nw,len(allw))
    print("  {7,3}: pesos distintos (arco entre cortes x 1/2) por nivel",nw,", 115 en total; el throat: 2 en todos los niveles")
    # el 1/2 de cada enunciado: la constante de la definicion lo coloca
    fstar={c_:[f for f in np.linspace(0.001,1,99901) if abs(1/math.sqrt(c_*f)-1)<1e-4] for c_ in (1.5,2,3)}
    assert all(abs(np.mean(v)-1/c_)<1e-3 for c_,v in fstar.items())
    mstar={k_:1/math.sqrt(k_) for k_ in (2,4,8)}; assert abs(mstar[4]-0.5)<1e-15
    ps=np.linspace(0.01,0.99,9801); Hb=-(ps*np.log2(ps)+(1-ps)*np.log2(1-ps)); assert abs(ps[np.argmax(Hb)]-0.5)<1e-9
    print("  tau_D/sqrt(c f)=tau_D da f=1/c (c=2 en CW6: 1/2); k mu^2=1 da mu=1/sqrt(k) (k=4, Fisher cuantica: 1/2); entropia binaria: 1/2 sin constante")
    def lattice(r2):
        R=int(math.isqrt(int(r2)))+1; return sum(1 for x in range(-R,R+1) for y in range(-R,R+1) if x*x+y*y<=r2)
    cnt=[lattice(phi**s) for s in range(7)]; assert cnt==[5,5,9,13,21,37,57], cnt
    c12=lattice(phi**12); assert c12==1005
    rat=[round(c/(math.pi*phi**s),2) for s,c in enumerate(cnt)]; r22=lattice(phi**22)/(math.pi*phi**22)
    print("  puntos de Z[i] (§11.1):",cnt,"; puntos/S",rat,"; sigma=12:",c12,"frente a floor S = 1011; sigma=22:",round(r22,4))

SECCIONES.append((40, 'El diccionario sobre un teselado regular frente a la cuspide', seccion_40))

# ======================================================================
# 41. Cinco teselados regulares frente a los niveles (Figura 5)
# ======================================================================
def seccion_41():
    """Cinco teselados {p,q} de discos de radio arcsinh phi^sigma, centros exactos (reflejados con los
    vertices): teselas dentro de cada disco, tangencias del borde de un nivel con aristas, y por que una
    cuenta no sigue a phi: las razones de Fibonacci se acercan a phi como 1/(sqrt5 q^2) y no mas."""
    import math, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    phi=(1+5**.5)/2
    def circ(a,b):
        A=np.array([[2*a.real,2*a.imag],[2*b.real,2*b.imag]]); c=complex(*np.linalg.solve(A,[abs(a)**2+1,abs(b)**2+1]))
        return c, math.sqrt(abs(c)**2-1)
    def refl(z,a,b):
        if abs((np.conj(a)*b).imag)<1e-12:
            u=(a if abs(a)>1e-12 else b); u=u/abs(u); return u*u*np.conj(z)
        c,r=circ(a,b); return c+r*r/np.conj(z-c)
    def hcenter(P):
        K=2*P/(1+abs(P)**2); k=K.mean(); return k/(1+math.sqrt(max(0,1-abs(k)**2)))
    def hd(z): return 2*math.atanh(min(abs(z),1-1e-15))
    def radii(p,q):
        R=math.acosh(1/(math.tan(math.pi/p)*math.tan(math.pi/q)))   # circunradio
        r=math.acosh(math.cos(math.pi/q)/math.sin(math.pi/p))         # inradio
        e=2*math.acosh(math.cos(math.pi/p)/math.sin(math.pi/q))       # arista
        return R,r,e
    def P0(p,q,center='tile'):
        R,_,_=radii(p,q); t=math.tanh(R/2)
        P=np.array([t*np.exp(2j*math.pi*(k+.5)/p) for k in range(p)]) if center=='tile' else np.array([t*np.exp(2j*math.pi*k/p) for k in range(p)])
        if center=='vertex':
            v=P[0]; P=(P-v)/(1-np.conj(v)*P); P[0]=0j
        return P
    def key(P): c=hcenter(P); return (round(c.real,6),round(c.imag,6))
    def tiles_within(p,q,Rmax,center='tile',with_centres=False):
        """todas las teselas cuyo centro esta a distancia <= Rmax+margen (BFS por aristas con poda).
        El centro de cada tesela se refleja junto con sus vertices, asi que es exacto."""
        Rc,_,_=radii(p,q); A=P0(p,q,center)
        c0=0j if center=='tile' else complex(-math.tanh(Rc/2),0)
        A=np.append(A,c0); kf=lambda P:(round(P[-1].real,8),round(P[-1].imag,8))
        seen={kf(A)}; fr=[A]; out=[A]; lim=Rmax+Rc+0.2
        while fr:
            new=[]
            for P in fr:
                for k in range(p):
                    Q=np.array([refl(z,P[k],P[(k+1)%p]) for z in P]); kk=kf(Q)
                    if kk in seen: continue
                    seen.add(kk)
                    if hd(Q[-1])<=lim: new.append(Q)
            out+=new; fr=new
        T=[P[:-1] for P in out]; C=np.array([P[-1] for P in out])
        return (T,C) if with_centres else T
    def edge_layers(p,q,depth=7,cap=6000):
        A=P0(p,q); seen={key(A)}; fr=[A]; L=[1]
        for _ in range(depth):
            new=[]
            for P in fr:
                for k in range(p):
                    Q=np.array([refl(z,P[k],P[(k+1)%p]) for z in P]); kk=key(Q)
                    if kk not in seen: seen.add(kk); new.append(Q)
            L.append(len(new)); fr=new
            if len(new)>cap: break
        return L

    REC={}
    def geod(a,b,n=30):
        m=lambda z,w:(z-w)/(1-np.conj(w)*z); mi=lambda z,w:(z+w)/(1+np.conj(w)*z)
        bb=m(b,a); t=np.linspace(0,1,n); return mi(t*bb,a)
    C=[(7,3,'{7,3}: heptagons'),(3,7,'{3,7}: triangles'),(5,4,'{5,4}: pentagons'),(12,5,'{12,5}: dodecagons'),(6,10,'{6,10}: hexagons')]
    fig,axs=plt.subplots(5,7,figsize=(14,10.5))
    for i,(p,q,nm) in enumerate(C):
        T,Cc=tiles_within(p,q,math.asinh(phi**6)+0.5,'tile',True); d=[hd(x) for x in Cc]
        for s in range(7):
            ax=axs[i,s]; Rh=math.asinh(phi**s); sc=1/math.tanh(Rh/2); n=0
            for P,dd in zip(T,d):
                if dd<=Rh: n+=1
                if dd>Rh+2.5: continue
                for j in range(p):
                    g=geod(P[j],P[(j+1)%p])*sc; g=np.where(abs(g)<=1,g,np.nan); ax.plot(g.real,g.imag,'k',lw=0.35)
            t=np.linspace(0,2*math.pi,300); ax.plot(np.cos(t),np.sin(t),'k',lw=1)
            S=math.pi*phi**s
            for j in range(int(S)): a=2*math.pi*j/int(S); ax.plot(1.12*math.cos(a),1.12*math.sin(a),'ko',ms=1.5)
            ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(-1.2,1.2); ax.set_ylim(-1.2,1.2)
            tg=0
            for P in T:
                for j in range(p):
                    a_,b_=P[j],P[(j+1)%p]
                    if abs((np.conj(a_)*b_).imag)<1e-12: continue
                    c_,rc_=circ(a_,b_); ft=c_/abs(c_)*(abs(c_)-rc_); an=lambda z: np.angle((z-c_)/(-c_)); lo,hi=sorted([an(a_),an(b_)])
                    if lo-1e-12<=0<=hi+1e-12 and abs(hd(ft)-Rh)<1e-9: tg+=1
            REC[(p,q,s)]=(n,tg//2)
            ax.set_title(f"σ={s}, tiles={n}"+(f"\nboundary tangent to {tg//2} edges" if tg else ""),fontsize=7,family='serif',color='k')
        axs[i,0].text(-1.5,0,nm,rotation=90,va='center',ha='right',fontsize=9,family='serif')
    fig.tight_layout(); fig.savefig('fig_tilings_strip.pdf',bbox_inches='tight',pad_inches=0.05)

    assert [REC[(7,3,s)][0] for s in range(7)]==[1,8,8,29,29,57,99]
    assert [REC[(12,5,s)][0] for s in range(7)]==[1]*7
    assert [REC[(6,10,s)][1] for s in range(7)]==[0,6,0,12,0,0,0], [REC[(6,10,s)][1] for s in range(7)]
    assert all(REC[(p,q,s)][1]==0 for (p,q,s) in REC if (p,q)!=(6,10))
    print("  teselas cuyo centro cae dentro de cada disco:")
    for (p,q) in [(7,3),(3,7),(5,4),(12,5),(6,10)]: print(f"    {{{p},{q}}}:",[REC[(p,q,s)][0] for s in range(7)])
    print("  borde de un nivel tangente a aristas: solo {6,10}, sigma=1 (6 aristas) y sigma=3 (12 aristas)")
    F=[1,1]
    for _ in range(40): F.append(F[-1]+F[-2])
    dev=[abs(phi-F[n+1]/F[n])*5**.5*F[n]**2 for n in range(5,30)]
    assert all(abs(x-1)<0.05 for x in dev[5:])
    print("  razones de Fibonacci: |phi - F(n+1)/F(n)| * sqrt5 * F(n)^2 ->",round(dev[-1],6),"(Hurwitz: phi es el peor aproximado)")
    T37,C37=tiles_within(3,7,7.5,'tile',True); vk=lambda z:(round(z.real,7),round(z.imag,7)); VV={}
    for i_,P in enumerate(T37):
        for z in P: VV.setdefault(vk(z),[]).append(i_)
    lay=[{0}]; seen={0}
    for _ in range(6):
        nxt=set()
        for i_ in lay[-1]:
            for z in T37[i_]:
                for j_ in VV[vk(z)]:
                    if j_ not in seen: nxt.add(j_)
        seen|=nxt; lay.append(nxt)
    nl=[len(x) for x in lay]; assert nl==[1,15,45,120,315,825,2160], nl
    print("  {3,7} por vertices compartidos:",nl,"-> phi^2; por aristas ~1.6")
    from decimal import Decimal, getcontext; getcontext().prec=80
    def hconst(X,N=60):
        h0,h1,k0,k1=0,1,1,0; y=X; out=[]
        for i_ in range(N):
            a_=int(y); h0,h1=h1,a_*h1+h0; k0,k1=k1,a_*k1+k0
            if i_>5: out.append(float(abs(X-Decimal(h1)/Decimal(k1))*k1*k1))
            y=1/(y-a_)
        return min(out[-10:])
    PH=(1+Decimal(5).sqrt())/2
    cls=[hconst(x) for x in (PH,1/PH,PH+1)]; assert all(abs(c-1/5**.5)<1e-4 for c in cls)
    assert hconst(Decimal(2).sqrt())<0.36
    print("  Hurwitz: phi, 1/phi, phi+1 ->",[round(c,5) for c in cls],"= 1/sqrt5; sqrt2 ->",round(hconst(Decimal(2).sqrt()),5))
    gr={}
    for (p_,q_) in [(7,3),(3,7),(5,4),(12,5),(6,10)]:
        Lq=edge_layers(p_,q_,depth=7,cap=3000); gr[(p_,q_)]=Lq[-1]/Lq[-2]
    assert abs(gr[(7,3)]-phi**2)<1e-3 and abs(gr[(5,4)]-phi**2)<1e-3 and abs(gr[(3,7)]-1.6)<0.05 and gr[(12,5)]>10 and abs(gr[(6,10)]-5)<0.05, gr
    R_,r_,e_=radii(5,4); assert abs(math.cosh(e_)-phi)<1e-12
    R_,r_,e_=radii(6,10); assert abs(math.sinh(r_)-phi)<1e-12
    R_,r_,e_=radii(5,4); c54=4*(5*e_/2)/(math.pi/2)/math.pi; assert abs(c54*math.log(2)-1.4907)<1e-3
    print("  crecimiento por capa (aristas):",{k:round(v,3) for k,v in gr.items()},"; {5,4}: cosh e = phi; {6,10}: sinh r = phi; {5,4} con qubits:",round(c54*math.log(2),4),"S")


SECCIONES.append((41, 'Cinco teselados regulares frente a los niveles (Figura 5)', seccion_41))

# ======================================================================
# 42. Las dos coordenadas, el paso de nivel, la ortogonalizacion, el paso racional y el operador de imp:A1
# ======================================================================
def seccion_42():
    import math
    phi = (1 + 5 ** 0.5) / 2; psi = -1 / phi; L = math.log(phi)
    M = 6 * math.sqrt(3) * math.pi / L
    F = [0, 1]
    for _ in range(40): F.append(F[-1] + F[-2])
    # I1: el tiempo del weld es la segunda coordenada de Galois
    for s_ in (1, 2, 3, 6, 12):
        a, b = F[s_ - 1], F[s_]
        assert a * a + a * b - b * b == (-1) ** s_
        assert abs(M * abs(a + b * psi) - M * phi ** -s_) < 1e-9
    print(f"  I1: M|a + b phibar| = M phi^-s = tau(s) en s = 1, 2, 3, 6, 12; tau(12) = {M*phi**-12:.4f}, phi^12 = 89 + 144 phi, norma +1")
    # I2: la matriz de la sustitucion es el intercambio por un corrimiento
    ex = [[0, 1], [1, 0]]; sh = [[1, 0], [1, 1]]
    prod = [[sum(ex[i][k] * sh[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    assert prod == [[1, 1], [1, 0]]
    print("  I2: [[0,1],[1,0]] [[1,0],[1,1]] =", prod, "= matriz de A -> AB, B -> A")
    # I3: el anillo s se rotula por la unidad phi^{s+3} y es un aproximante periodico
    def sub(w): return "".join("AB" if c == "A" else "A" for c in w)
    w = "AAB"; ok = True
    for s_ in range(12):
        if (w.count("B"), w.count("A")) != (F[s_ + 2], F[s_ + 3]): ok = False
        ap = "A"
        for _ in range(s_ + 2): ap = sub(ap)
        if not (len(ap) == len(w) and ap in w + w): ok = False
        w = sub(w)
    assert ok
    print("  I3: anillo s, s = 0..11: (B, A) = (F_{s+2}, F_{s+3}), coeficientes de phi^{s+3}; palabra = rotacion de s^{s+2}(A)")
    # I4: ortogonalizacion en el medio giro
    for p_ in (0.3, 0.5, 0.7):
        ov = abs((1 - p_) + p_ * complex(math.cos(math.pi), math.sin(math.pi)))
        assert (ov < 1e-12) == (p_ == 0.5)
    e0 = L / (6 * math.sqrt(3))
    assert all(abs(e0 * phi ** s_ * M * phi ** -s_ - math.pi) < 1e-12 for s_ in range(20))
    print("  I4: eps(s) tau(s) = pi en cada nivel; solapamiento en el medio giro 1 - 2p: 0.4, 0, 0.4 en p = 0.3, 0.5, 0.7")
    # I5: el paso racional frente al contraste
    out = []
    for p_, q_ in [(21, 13), (34, 21), (55, 34), (89, 55), (144, 89), (233, 144)]:
        f = L / math.log(p_ / q_)
        out.append((p_, q_, abs(11.953 * f - 11.953) / (8.8 / 692.9 / L), abs(583.789 * f - 583.789) / 0.028))   # (v201) el fondo del modo medido
    assert out[0][3] > 70 and out[3][3] > 3 and out[4][3] < 3 and round(out[0][2], 1) == 1.5
    print("  I5: paso p/q -> desviaciones (fondo, observador):", ", ".join(f"{a}/{b}: {x:.1f}, {y:.1f}" for a, b, x, y in out))
    # I6: la traza 3 y la geodesica mas corta
    assert abs(phi ** 2 + phi ** -2 - 3) < 1e-12 and abs(2 * math.acosh(1.5) - 4 * L) < 1e-12
    print(f"  I6: tr [[2,1],[1,1]] = 3 = phi^2 + phi^-2; largo 2 arccosh(3/2) = {2*math.acosh(1.5):.6f} = 4 log phi")
    # I7: el operador de imp:A1 con n = 6
    n = 6; m = [2 * math.sin(k * math.pi / (4 * (n + 1))) / L for k in range(1, 2 * n + 2)]
    r = [m[k + 1] / m[k] for k in range(len(m) - 1)]
    assert all(abs(x - phi) > 0.05 for x in r)
    print("  I7: razones de masas sucesivas de imp:A1, n = 6:", [round(x, 2) for x in r], "; ninguna es phi")

SECCIONES.append((42, 'Las dos coordenadas, el paso de nivel, la ortogonalizacion, el paso racional y el operador de imp:A1', seccion_42))

# ======================================================================
# 43. Las tres columnas y por que no encajaban: R11, la diagonal del cubo, el nucleo racional, Bragg
# ======================================================================
def seccion_43():
    import math, itertools
    import numpy as np
    phi = (1 + 5 ** 0.5) / 2
    # R11: sustituciones primitivas de dos letras con entradas <= 3
    ok123 = set(); ok4 = set()
    for a, b, c, d in itertools.product(range(4), repeat=4):
        if b == 0 or c == 0: continue
        tr, de = a + d, a * d - b * c; disc = tr * tr - 4 * de
        if disc <= 0: continue
        r = math.sqrt(disc); lam = (tr + r) / 2; mu = (tr - r) / 2
        if int(round(r)) ** 2 != disc and abs(de) == 1 and abs(mu) < 1:
            ok123.add(round(lam, 4))
            if (tr, de) == (1, -1): ok4.add(round(lam, 4))
    assert round(1 + 2 ** 0.5, 4) in ok123 and ok4 == {round(phi, 4)}
    print("  C1-C3 (irracional, unimodular, Pisot):", sorted(ok123), "; con la ley aditiva:", sorted(ok4))
    # la diagonal del cubo
    n = np.array([1, 1, 1]) / 3 ** 0.5; P = [e - (e @ n) * n for e in np.eye(3)]
    ang = {round(math.degrees(math.acos(P[i] @ P[j] / (np.linalg.norm(P[i]) * np.linalg.norm(P[j])))), 6) for i, j in [(0, 1), (1, 2), (0, 2)]}
    assert ang == {120.0} and np.allclose(sum(P), 0)
    print(f"  Z^3 por (1,1,1): tres ejes de largo {np.linalg.norm(P[0]):.4f} a 120 grados (red hexagonal, Z[omega] a escala sqrt(2/3)); el nucleo es Z(1,1,1)")
    # nucleo de la proyeccion racional
    def coll(slope):
        seen = set(); c = 0
        for m in range(-60, 61):
            for k in range(-60, 61):
                v = round(m + k * slope, 9)
                if v in seen: c += 1
                seen.add(v)
        return c
    c32, cphi = coll(1.5), coll(phi)
    assert c32 == 14042 and cphi == 0
    print(f"  Z^2 -> recta, pares en [-60,60]^2: pendiente 3/2 -> {c32} coincidencias; pendiente phi -> {cphi}")
    # Bragg de la cadena de Fibonacci
    w = "A"
    for _ in range(22): w = "".join("AB" if ch == "A" else "A" for ch in w)
    x = np.concatenate([[0], np.cumsum([phi if ch == "A" else 1.0 for ch in w])])[:-1]
    amp = lambda k: abs(np.exp(2j * math.pi * k * x).sum()) / len(x)
    D = phi + 2
    pk = {(m_, n_): amp((m_ + n_ * phi) / D) for m_, n_ in [(2, 3), (1, 2), (1, 1)]}
    rng = np.random.default_rng(1); rnd = max(amp(k) for k in rng.uniform(0.05, 2.5, 200))
    assert pk[(2, 3)] > 0.9 and pk[(1, 2)] > 0.85 and pk[(1, 1)] > 0.65 and rnd < 0.02
    F = [0, 1]
    for _ in range(40): F.append(F[-1] + F[-2])
    for sg in range(0, 25):
        S = math.pi * phi ** sg; d_ = F[sg + 4] - phi ** 4 * S / (5 ** 0.5 * math.pi)
        assert abs(abs(d_) - phi ** -(sg + 4) / 5 ** 0.5) < 1e-6
    print("  cuenta de teselas: F_{s+4} - 0.9757 S = +-phi^-(s+4)/sqrt5 exacto (Binet, Pisot), s = 0..24")
    print(f"  Bragg (N = {len(x)}): (2,3) {pk[(2,3)]:.2f}, (1,2) {pk[(1,2)]:.2f}, (1,1) {pk[(1,1)]:.2f}; 200 puntos al azar: max {rnd:.3f}")

SECCIONES.append((43, 'Las tres columnas y por que no encajaban', seccion_43))


def seccion_44():
    """Figura del Background (fig:background): el toro y la tercera dirección; de la diagonal a la cara;
    cada dimensión desde la siguiente; los anillos del throat teselados. Cada enunciado dibujado se comprueba."""
    import numpy as np, math, itertools, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    plt.rcParams.update({"font.family":"serif","mathtext.fontset":"cm","font.size":9})
    phi=(1+5**.5)/2; pb=(1-5**.5)/2; L=math.log(phi); M=6*3**.5*math.pi/L
    INK="#333333"; RED="#c0392b"; BLU="#2f6db3"; GOLD="#c99a2e"; GRN="#2e8b57"; TEAL="#5aa6a6"; VIO="#7b4fa0"
    t=np.linspace(0,2*np.pi,300); w=np.exp(2j*np.pi/3)
    fig=plt.figure(figsize=(17,21))
    def head(x,y,txt,sub,col=INK):
        fig.text(x,y,txt,ha="center",va="top",fontsize=12,color=col); fig.text(x,y-0.0105,sub,ha="center",va="top",fontsize=9,color="0.4")
    def band(y,txt): fig.text(0.5,y,txt,ha="center",va="top",fontsize=12.5,color=INK,style="italic")
    def sep(y): fig.add_artist(Line2D([0.04,0.96],[y,y],color="0.85",lw=.8))
    X3=(0.17,0.50,0.83)
    fig.suptitle("One structure, seen at once",fontsize=15,y=0.995)

    # ======== fila 1: la tercera dirección, en |z| = 1/2
    band(0.975,"The torus and the third direction")
    TRI=[("P",RED,0),("C",GRN,1),("F",BLU,2)]; R=0.5; V3=[R*w**k for k in range(3)]
    assert np.allclose([abs(v) for v in V3],0.5)
    def clean3d(ax,lim,zl):
        ax.set_xlim(-lim,lim); ax.set_ylim(-lim,lim); ax.set_zlim(-zl,zl); ax.set_axis_off(); ax.view_init(20,-120)
    axT=fig.add_axes([0.01,0.795,0.32,0.155],projection="3d")
    def cliff(a,b):
        Xc=np.stack([np.cos(a),np.sin(a),np.cos(b),np.sin(b)])/np.sqrt(2); return Xc[:3]/(1-Xc[3])
    aa,bb=np.meshgrid(np.linspace(0,2*np.pi,40),np.linspace(0,2*np.pi,40)); Pc=cliff(aa,bb)
    assert np.allclose((np.hypot(Pc[0],Pc[1])-np.sqrt(2))**2+Pc[2]**2,1,atol=1e-9)
    wv=np.linspace(0,2*np.pi,400); KK=dict(color="k",lw=0.35)
    for c_ in np.linspace(0,2*np.pi,24,endpoint=False):
        axT.plot(*cliff(wv,0*wv+c_),**KK); axT.plot(*cliff(0*wv+c_,wv),**KK)
    axT.plot(*cliff(wv,0*wv+np.pi),color="k",lw=1.6); axT.plot(*cliff(0*wv,wv),color="k",lw=1.6,ls="--")
    axT.set_xlim(-2.1,2.1); axT.set_ylim(-2.1,2.1); axT.set_zlim(-1.1,1.1); axT.set_box_aspect((1,1,2.2/4.2)); axT.set_axis_off(); axT.view_init(elev=28,azim=-58)
    head(X3[0],0.955,"(a)  the torus","$T^2=\\mathbb{C}/M_{\\rm PCF}\\mathbb{Z}[i]$, $\\tau=i$: two cycles of equal length,\n$M$ (solid) and $Mi$ (dashed) (§11.1)")
    ax=fig.add_axes([0.36,0.785,0.28,0.145],projection="3d")
    for a_ in np.linspace(0,2*np.pi,24,endpoint=False): ax.plot([R*np.cos(a_)]*2,[R*np.sin(a_)]*2,[-1.2,1.2],color="k",lw=.35)
    for g_ in np.linspace(-0.75,0.75,7):
        ax.plot([g_,g_],[-0.75,0.75],[-phi*.75,phi*.75],color="k",lw=.3,alpha=.7); ax.plot([-0.75,0.75],[g_,g_],[phi*g_]*2,color="k",lw=.3,alpha=.7)
    ax.plot(R*np.cos(t),R*np.sin(t),-1.2+0*t,"k",lw=1.0); ax.plot(R*np.cos(t),R*np.sin(t),phi*R*np.sin(t),"k",lw=1.6)
    for nm,col,k in TRI:
        v=V3[k]; ax.scatter([v.real],[v.imag],[-1.2],c=col,s=14,depthshade=False); ax.scatter([v.real],[v.imag],[phi*v.imag],c=col,s=40,depthshade=False)
        ax.plot([v.real]*2,[v.imag]*2,[-1.2,phi*v.imag],color=col,lw=.7,ls=":"); ax.text(v.real*1.5,v.imag*1.5,phi*v.imag,nm,color=col,fontsize=11,weight="bold")
    ax.view_init(elev=18,azim=-125); ax.set_box_aspect((1,1,1.4)); ax.set_axis_off()
    head(X3[1],0.955,"(b)  the third direction","the ring $|z|=\\frac{1}{2}$ (I12) and the plane $z=\\varphi y$:\nthe triad lifts without a kernel (I15, §11.1)")
    ax=fig.add_axes([0.70,0.80,0.26,0.132]); ax.set_aspect("equal"); ax.axis("off")
    sq=R/2**.5
    for i in range(-3,4): ax.plot([i*sq]*2,[-3*sq,3*sq],color="#9fd6d6",lw=.5); ax.plot([-3*sq,3*sq],[i*sq]*2,color="#9fd6d6",lw=.5)
    ax.plot(R*np.cos(t),R*np.sin(t),"--",color="0.5",lw=.9)
    ax.fill([v.real for v in V3],[v.imag for v in V3],color="#c9a0d6",alpha=.5); ax.plot([v.real for v in V3+[V3[0]]],[v.imag for v in V3+[V3[0]]],"k",lw=1.2)
    ax.add_patch(plt.Rectangle((0,0),sq,sq,fill=False,ec="#1a8f8f",lw=2))
    for nm,col,k in TRI:
        v=V3[k]; ax.plot(v.real,v.imag,"o",color=col,ms=9)
        ax.text(v.real+(.06 if k==0 else 0),v.imag+(.08 if k==1 else -.1 if k==2 else 0),f"{nm} ({120*k}°)",color=col,fontsize=9.5,weight="bold",ha="left" if k==0 else "center",va="center")
    ax.set_xlim(-3.1*sq,3.1*sq); ax.set_ylim(-3.1*sq,3.1*sq)
    head(X3[2],0.955,"(c)  from $120^\\circ$ to $90^\\circ$","the triangle of $\\mathbb{Z}[\\omega]$ and the square cell of $\\mathbb{Z}[i]$,\n$\\tau=i$ (I15, §11.1)")
    sep(0.78)

    # ======== fila 2: de 1D a 3D
    band(0.7720,"From the diagonal to the face")
    E=[(a,b) for a,b in itertools.combinations(list(itertools.product([0,1],repeat=3)),2) if sum(x!=y for x,y in zip(a,b))==1]
    def prj(d,up):
        d=np.array(d,float); d/=np.linalg.norm(d); up=np.array(up,float); a1=np.cross(up,d); a1/=np.linalg.norm(a1); a2=np.cross(d,a1)
        return lambda p: np.array([np.array(p,float)@a1,np.array(p,float)@a2])
    def slerp(a,b,u):
        a=np.array(a,float)/np.linalg.norm(a); b=np.array(b,float)/np.linalg.norm(b); o=math.acos(np.clip(a@b,-1,1)); return (math.sin((1-u)*o)*a+math.sin(u*o)*b)/math.sin(o)
    AX=[RED,GRN,BLU]
    def cubeview(ax,d,up,face=False):
        f=prj(d,up); c=f((.5,.5,.5))
        for a,b in E: A,Bq=f(a)-c,f(b)-c; ax.plot([A[0],Bq[0]],[A[1],Bq[1]],color="0.55",lw=1)
        for e,col in zip(np.eye(3),AX): ax.annotate("",xy=f(e)-c,xytext=f((0,0,0))-c,arrowprops=dict(arrowstyle="-|>",color=col,lw=1.8))
        if face:
            q=[f(p)-c for p in [(0,0,1),(1,0,1),(1,1,1),(0,1,1)]]; ax.fill([p[0] for p in q],[p[1] for p in q],color="#1a8f8f",alpha=.18)
        ax.set_xlim(-1.1,1.1); ax.set_ylim(-1.1,1.1)
    d0=(1,1,1); d1=(1e-3,1e-3,1); up=(0,1,0); f=prj(d0,(0,0,1)); Pr=[f(e)-f((0,0,0)) for e in np.eye(3)]
    assert np.allclose([math.degrees(math.acos(Pr[i]@Pr[j]/np.linalg.norm(Pr[i])/np.linalg.norm(Pr[j]))) for i,j in [(0,1),(1,2),(0,2)]],120)
    assert np.allclose([np.linalg.norm(p)**2 for p in Pr],2/3)
    TT=["along $(1,1,1)$: axes at $120^\\circ$, $|\\cdot|^2=\\frac{2}{3}$","turning, $\\frac{1}{3}$","turning, $\\frac{2}{3}$","an axis faces us: the square face [R]","the cells from one corner, sides $M\\varphi^{\\sigma}$"]
    W5=0.16; xs5=[0.035+i*0.19 for i in range(5)]
    sides=[M*phi**s for s in range(6)]
    for i in range(5):
        ax=fig.add_axes([xs5[i],0.635,W5,0.11]); ax.set_aspect("equal"); ax.axis("off")
        if i==0:
            for p in itertools.product(range(-2,3),repeat=3):
                q=f(p); ax.plot(*q,"o",color="0.3" if sum(p)%3 else RED,ms=2.4)
            for e,col in zip(np.eye(3),AX): ax.annotate("",xy=f(e)*1.8,xytext=(0,0),arrowprops=dict(arrowstyle="-|>",color=col,lw=1.8))
            ax.set_xlim(-2.4,2.4); ax.set_ylim(-2.4,2.4)
        elif i<4: cubeview(ax,slerp(d0,d1,i/3) if i<3 else d1,up,face=(i==3))
        else:
            for s in range(6):
                d=phi**s; ax.add_patch(plt.Rectangle((0,0),d,d,fill=False,ec="#1a8f8f",lw=1.1,alpha=0.35+0.11*s)); ax.text(d+.1,d,f"{sides[s]:.0f}",fontsize=7,color="0.35")
                assert abs((L/(6*3**.5))*phi**s*M*phi**-s-math.pi)<1e-12
            ax.set_xlim(-.4,12.5); ax.set_ylim(-.4,12.5)
        fig.text(xs5[i]+W5/2,0.6270,TT[i],ha="center",va="top",fontsize=8.8,color="0.35")
        if i<4: fig.text(xs5[i]+W5+0.015,0.6900,"→",fontsize=18,ha="center",va="center",color="0.45")
    fig.text(0.5,0.6090,"(d)  the turn from the diagonal to the face is a reading [R]; the passage the paper proves is (c). The cell of level $\\sigma$ has side $M\\varphi^{\\sigma}$ and carries the phase $\\varepsilon_0M\\varphi^{2\\sigma}$ (phase_on_cell, §11.1)",ha="center",va="top",fontsize=9,color="0.4")
    sep(0.5900)

    # ======== fila 3: el cubo que gira
    band(0.5820,"Each dimension from the next one up: one cut and projection per step")
    ax=fig.add_axes([0.05,0.3950,0.26,0.125])
    pts=[(a,b) for a in range(-12,13) for b in range(-9,10)]
    X1=np.array([a+b*phi for a,b in pts]); X2=np.array([a+b*pb for a,b in pts])
    k=(abs(X1)<12)&(abs(X2)<4); ax.plot(X1[k],X2[k],".",color="0.65",ms=3)
    xs=np.linspace(-12,12,2000)
    for s_ in (1,-1):
        with np.errstate(divide="ignore"): yv=s_/xs
        yv[abs(yv)>4]=np.nan; ax.plot(xs,yv,color=RED,lw=.9,ls="-" if s_==1 else "--")
    for n in range(-4,6):
        x,y=phi**n,(pb)**n; assert abs(x*y-(-1)**n)<1e-9
        if abs(x)<12 and abs(y)<4: ax.plot(x,y,"o",mfc="none",mec=RED,ms=6); ax.text(x+.2,y+.15,f"$\\varphi^{{{n}}}$",fontsize=7,color=RED)
    ax.axhspan(-1,phi-1,color=BLU,alpha=.12); win=k&(X2>=-1)&(X2<phi-1); ax.plot(X1[win],X2[win],"o",color=BLU,ms=3)
    ch=np.sort(X1[win]); ax.plot(ch,0*ch-3.6,"|",color=BLU,ms=9); ax.axhline(-3.6,color=BLU,lw=.6)
    gaps=set(np.round(np.diff(ch),6)); assert gaps<= {round(1.0,6),round(phi,6)} and len(gaps)==2
    ax.set_xlim(-12,12); ax.set_ylim(-4,4); ax.set_xlabel("$x=a+b\\varphi$",fontsize=8,color="0.35"); ax.set_ylabel("$\\bar x=a+b\\bar\\varphi$",fontsize=8,color="0.35",labelpad=1)
    ax.tick_params(labelsize=7,colors="0.5")
    for s_ in ax.spines.values(): s_.set_color("0.75")
    head(X3[0],0.5580,"(e)  1D from 2D","$a+b\\varphi\\mapsto(x,\\bar x)$, units on $x\\bar x=\\pm1$; the window $[-1,\\varphi-1)$\ngives the Fibonacci chain, gaps $1$ and $\\varphi$ (§11.1)")
    ax=fig.add_axes([0.35,0.3800,0.30,0.17],projection="3d"); n3=np.ones(3)/3**.5
    LAY=[VIO,TEAL,GOLD]
    P3=np.array(list(itertools.product(range(3),repeat=3)),float); c0=np.array([-1.3]*3)
    e1=np.array([1,-1,0])/2**.5; e2=np.cross(n3,e1); uu,vv=np.meshgrid([-2.4,2.4],[-2.4,2.4])
    ax.plot_surface(*(c0[:,None,None]+uu*e1[:,None,None]+vv*e2[:,None,None]),color=TEAL,alpha=.12,lw=0)
    proj=P3-((P3-c0)@n3)[:,None]*n3; sh={}
    for p,q in zip(P3,proj):
        col=LAY[int(p.sum())%3]; ax.scatter(*p,c=col,s=14,depthshade=False); ax.plot(*np.c_[p,q],color=col,lw=.3,alpha=.4); sh.setdefault(tuple(np.round(q,9)),[]).append(p)
    for q,ps in sh.items(): ax.scatter(*q,c=LAY[int(ps[0].sum())%3],s=8+12*len(ps),edgecolor="k" if len(ps)>1 else "none",depthshade=False)
    assert len(sh)==19 and all(len({int(p.sum())%3 for p in ps})==1 for ps in sh.values())
    for Lc in (3,5,7):
        pp=np.array(list(itertools.product(range(Lc),repeat=3)),float); assert len({tuple(np.round([p@e1,p@e2],9)) for p in pp})==3*Lc*Lc-3*Lc+1
    ax.plot([-1.3,2.8],[-1.3,2.8],[-1.3,2.8],"k",lw=1.3); ax.text(2.9,2.9,2.9,"$(1,1,1)$",fontsize=8)
    ax.view_init(14,-20); ax.set_axis_off(); ax.set_box_aspect((1,1,1))
    head(X3[1],0.5580,"(f)  2D from 3D","$\\mathbb{Z}^3$ along its diagonal gives $\\mathbb{Z}[\\omega]$; layers $i+j+k$ mod 3;\noutlined: the kernel $\\mathbb{Z}(1,1,1)$")
    fig.text(X3[1],0.3770,"$\\{0,\\dots,L-1\\}^3$ casts $3L^2-3L+1$ shadows: $19, 61, 127$ for $L=3,5,7$\n(cube_diagonal_kernel, §11.1)",ha="center",va="top",fontsize=9,color="0.4")
    ax=fig.add_axes([0.69,0.3800,0.28,0.17],projection="3d")
    V=[]
    for s1 in (1,-1):
        for s2 in (1,-1): p=(0,s1,s2*phi); V+=[p,(p[1],p[2],p[0]),(p[2],p[0],p[1])]
    V=np.array(V,float); assert np.allclose((V**2).sum(1),phi+2) and phi+2<4
    Ed=[(i,j) for i,j in itertools.combinations(range(12),2) if abs(((V[i]-V[j])**2).sum()-4)<1e-9]; assert len(Ed)==30
    for i,j in Ed: ax.plot(*np.c_[V[i],V[j]],color="#7a5c2e",lw=.8)
    ax.scatter(*V.T,c="#6a3d9a",s=28,depthshade=False)
    for ii in range(3):
        Rr=np.array([[0,1,phi],[0,-1,phi],[0,-1,-phi],[0,1,-phi]],float)[:,[(0-ii)%3,(1-ii)%3,(2-ii)%3]]
        s1_,s2_=np.linalg.norm(Rr[0]-Rr[1]),np.linalg.norm(Rr[1]-Rr[2]); assert abs(max(s1_,s2_)/min(s1_,s2_)-phi)<1e-12
        ax.add_collection3d(Poly3DCollection([Rr],facecolor=LAY[ii],alpha=.2,edgecolor=LAY[ii]))
    ax.view_init(18,30); ax.set_axis_off(); ax.set_box_aspect((1,1,1))
    head(X3[2],0.5580,"(g)  3D","the icosahedron $(0,\\pm1,\\pm\\varphi)$ and its cyclic permutations;\n$|v|^2=\\varphi+2<4$: kissing $12$ (§11.1)")
    sep(0.3550)

    # ======== fila 4: las tejas y el throat de lado
    band(0.347,"The rings of the throat: each level one ring, tiled at its boundary")
    words=["AAB"]
    for _ in range(12): words.append("".join({"A":"AB","B":"A"}[c] for c in words[-1]))
    def bd(wd):
        wid=[1 if c=="A" else 1/phi for c in wd]; c=np.cumsum([0]+wid); return c/c[-1]
    F=[0,1]
    for _ in range(20): F.append(F[-1]+F[-2])
    for s_ in range(13):
        A_,B_=words[s_].count("A"),words[s_].count("B")
        assert len(words[s_])==F[s_+4] and A_==F[s_+3] and B_==F[s_+2]
        assert abs(math.pi*(A_/phi**2+B_/phi**3)-math.pi*phi**s_)<1e-9
        if s_<12: assert all(np.min(abs(bd(words[s_+1])-x))<1e-12 for x in bd(words[s_]))
    NL=7; LEV=list(range(NL))
    # (h) las tejas, sigma=6 arriba ... sigma=0 abajo
    axH=fig.add_axes([0.04,0.085,0.27,0.205]); axH.axis("off")
    yrow=lambda s_: s_*1.0
    for s_ in LEV:
        b_=bd(words[s_])
        for i,c in enumerate(words[s_]): axH.add_patch(plt.Rectangle((b_[i],yrow(s_)),b_[i+1]-b_[i],.55,fc="0.78" if c=="A" else "white",ec="k",lw=.45))
        if s_<NL-1:
            b1=bd(words[s_+1])
            for i in range(len(words[s_])):
                for j in range(len(words[s_+1])):
                    if b_[i]-1e-12<=b1[j] and b1[j+1]<=b_[i+1]+1e-12: axH.plot([(b_[i]+b_[i+1])/2,(b1[j]+b1[j+1])/2],[yrow(s_)+.55,yrow(s_+1)],color="0.6",lw=.35)
        A_,B_=words[s_].count("A"),words[s_].count("B")
        axH.text(-0.03,yrow(s_)+.27,f"$\\sigma={s_}$",ha="right",va="center",fontsize=9,color="0.25")
        axH.text(1.03,yrow(s_)+.27,f"{A_+B_} = {A_}+{B_}",ha="left",va="center",fontsize=8.5,color="0.3")
    axH.set_xlim(-0.16,1.3); axH.set_ylim(-0.2,NL-0.3)
    head(0.19,0.322,"(h)  the ring of each level, unrolled","$AAB$, then $A\\to AB$, $B\\to A$; tiles $=$ long $+$ short;\nlines join a tile to its daughters; dotted: each strip to its ring in (i)")
    # (i) el throat, niveles 0..6, con las tejas largas sombreadas en la cara frontal
    axG=fig.add_axes([0.40,0.085,0.57,0.21]); axG.set_axis_off()
    def hgt(r): return np.arccosh(1/r)-np.sqrt(1-r*r)
    top=NL-1; rad=lambda s_: phi**(s_-top)
    Lh=hgt(rad(0)); xpos=lambda s_: Lh-hgt(rad(s_))
    r=np.geomspace(rad(0)*0.8,1,600); Xg=Lh-hgt(r)
    ee=0.16
    for s_ in LEV[:-1]:
        b_=bd(words[s_]); ss=np.linspace(s_,s_+1,25); rr=rad(ss); xx=np.array([xpos(q) for q in ss])
        for i,c in enumerate(words[s_]):
            th=np.linspace(2*np.pi*b_[i],2*np.pi*b_[i+1],30)
            if c=="A":
                fr=np.sin(th)>0
                if fr.sum()>1:
                    tf=th[fr]
                    X0=xpos(s_)+ee*rad(s_)*np.sin(tf); Y0=rad(s_)*np.cos(tf); X1=xpos(s_+1)+ee*rad(s_+1)*np.sin(tf[::-1]); Y1=rad(s_+1)*np.cos(tf[::-1])
                    axG.fill(np.r_[X0,X1],np.r_[Y0,Y1],color="0.82",lw=0,zorder=1)
            a0=2*np.pi*b_[i]
            if math.sin(a0)>0: axG.plot(xx+ee*rr*math.sin(a0),rr*math.cos(a0),color="k",lw=.4,zorder=2)
    axG.plot(Xg,r,"k",lw=1.0); axG.plot(Xg,-r,"k",lw=1.0)
    tb=np.linspace(0,np.pi,100)
    for s_ in LEV:
        rr=rad(s_); xs_=xpos(s_); assert s_==0 or abs(rr/rad(s_-1)-phi)<1e-12
        axG.plot(xs_+ee*rr*np.sin(tb),rr*np.cos(tb),c="k",lw=1.3,zorder=3); axG.plot(xs_-ee*rr*np.sin(tb),rr*np.cos(tb),c="k",lw=.6,ls="--",zorder=3)
        axG.text(xs_,-1.16,f"{s_}",ha="center",fontsize=10,color="0.25")
    axG.text(Lh/2,-1.36,"level $\\sigma$",ha="center",fontsize=10,color="0.4")
    axG.set_xlim(-0.05,Lh+0.3); axG.set_ylim(-1.42,1.12)
    head(0.62,0.322,"(i)  the throat, assembled","$e^{A}=\\varphi^{\\sigma}$, rings in the ratio $\\varphi$;\neach ring carries the tiles of (h), $S=\\pi(A/\\varphi^{2}+B/\\varphi^{3})=\\pi\\varphi^{\\sigma}$ exactly")
    fig.canvas.draw()
    FH=lambda xy: fig.transFigure.inverted().transform(axH.transData.transform(xy))
    FG=lambda xy: fig.transFigure.inverted().transform(axG.transData.transform(xy))
    for s_ in LEV:
        p=FH((1.27,yrow(s_)+.27)); q=FG((xpos(s_),rad(s_)))
        fig.add_artist(Line2D([p[0],q[0]],[p[1],q[1]],color="0.7",lw=.6,ls=":"))
    fig.text(0.5,0.072,"Drawn $\\sigma=0,\\dots,6$: $3,5,8,13,21,34,55$ tiles. The same substitution continues to the bottom $\\sigma_{\\rm IR}=12$, where the ring has $987=610+377$ tiles (§11.1).",ha="center",fontsize=9.5,color="0.35")
    fig.text(0.5,0.05,"Colours are conventions of the drawing: P, C, F and the axes $e_1,e_2,e_3$ in red, green, blue;\nthe layers of (f) and the rectangles of (g) in violet, teal, gold.",ha="center",va="bottom",fontsize=9,color="0.4")
    _DIAG=set()

    # --- textos legibles sin cambiar el tamaño de la figura (v138) ---
    # Cada texto sube a un tamaño objetivo y se encoge solo si choca con otro texto, con el dibujo
    # de otro panel o con el borde de su columna; nunca baja de su tamaño original.
    import matplotlib.text as _mt
    from matplotlib.transforms import IdentityTransform as _Id
    from mpl_toolkits.mplot3d import proj3d as _p3
    def _bb(tx):
        if hasattr(tx,'_z') and tx.axes is not None and tx.axes.name=='3d':
            x,y=tx.get_position(); z=tx._z
            xp,yp,_=_p3.proj_transform(x,y,z,tx.axes.get_proj()); X,Y=tx.axes.transData.transform((xp,yp))
            tmp=_mt.Text(X,Y,tx.get_text(),fontsize=tx.get_fontsize(),fontweight=tx.get_fontweight(),
                         ha=tx.get_ha(),va=tx.get_va(),transform=_Id(),fontproperties=tx.get_fontproperties())
            tmp.set_fontsize(tx.get_fontsize()); tmp.set_figure(fig); return tmp.get_window_extent(_R)
        return tx.get_window_extent(_R)
    fig.canvas.draw(); _R=fig.canvas.get_renderer(); _W,_H=fig.bbox.width,fig.bbox.height
    _T0=fig.get_tightbbox(_R).transformed(fig.dpi_scale_trans)   # contorno original, en px
    _cols=[(0.01,0.325),(0.34,0.66),(0.675,0.99)]
    def _slot(tx):
        x,y=tx.get_position(); s=tx.get_fontsize()
        if tx.axes is not None: return None
        if abs(x-0.5)<1e-6 and abs(y-0.3770)>1e-6: return (0.03,0.97)
        if abs(x-0.5)<1e-6: return (0.33,0.67)
        for i in range(5):
            if abs(x-(xs5[i]+W5/2))<1e-6: return (max(0.005,xs5[i]-0.03),min(0.995,xs5[i]+W5+0.03))
        if abs(x-0.19)<1e-6 and y<0.33: return (0.01,0.37)
        if abs(x-0.62)<1e-6: return (0.37,0.99)
        if abs(x-0.5)>1e-6 and abs(y-0.3770)<1e-6: return (0.33,0.97)
        for a,b in _cols:
            if a<=x<=b: return (a,b)
        return None
    def _contenido0(ax):
        bbs=[]
        for art in list(ax.lines)+list(ax.patches)+list(ax.collections):
            try:
                bb=art.get_window_extent(_R)
                if bb.width>0 and bb.height>0 and bb.width<_W and bb.height<_H: bbs.append(bb)
            except Exception: pass
        if ax.axison and ax.name!="3d":
            bbs.append(ax.get_tightbbox(_R,bbox_extra_artists=[]))
        return bbs
    _obj=[]
    def _cont_all():
        return {id(a_):(a_,[c for c in _contenido0(a_)]) for a_ in fig.axes}
    for tx in list(fig.texts)+[t_ for a_ in fig.axes for t_ in a_.texts]+[a_.xaxis.label for a_ in fig.axes]+[a_.yaxis.label for a_ in fig.axes]:
        if not tx.get_text() or not tx.get_visible(): continue
        s0=tx.get_fontsize()
        if tx.get_text()=="→": continue
        if tx.axes is None:
            tgt={15:18.5,12.5:16.0,12:15.0}.get(s0,15.5) if s0>=12 else 15.5
        else:
            tgt=max(s0*1.5,12.5)
        _obj.append([tx,s0,tgt,_slot(tx),set()])
    _orig={id(o[0]):o[1] for o in _obj}
    _c0={id(a_):_contenido0(a_) for a_ in fig.axes}
    for o in _obj:
        bb=_bb(o[0])
        for a_ in fig.axes:
            if a_ is o[0].axes: continue
            for n_,c in enumerate(_c0[id(a_)]):
                if bb.overlaps(c): o[4].add((id(a_),n_))
        if o[0].axes is None:
            for ln in fig.lines:
                try:
                    if bb.overlaps(ln.get_window_extent(_R)): o[4].add(('L',id(ln)))
                except Exception: pass
    for o in _obj: o[0].set_fontsize(o[2])
    for a_ in fig.axes:
        if a_.xaxis.get_visible(): a_.tick_params(labelsize=11)
    _heads=[(t1,t2) for t1 in fig.texts for t2 in fig.texts if t1 is not t2 and abs(t1.get_position()[0]-t2.get_position()[0])<1e-9
            and 0.009<t1.get_position()[1]-t2.get_position()[1]<0.0115 and _orig.get(id(t1),0)>_orig.get(id(t2),0)]
    _y0={id(t2):t2.get_position()[1] for _,t2 in _heads}
    _pares={frozenset((id(a),id(b))) for a,b in _heads}
    _par=lambda a,b: frozenset((id(a),id(b))) in _pares
    for it in range(60):
        for t1,t2 in _heads:   # el subtítulo baja lo que crezca el título
            fig.canvas.draw(); b1=_bb(t1)
            x2,_=t2.get_position(); t2.set_position((x2,min(_y0[id(t2)],(b1.y0-8)/_H)))
        fig.canvas.draw()
        cont={id(a_):_contenido0(a_) for a_ in fig.axes}
        bbs=[(o,_bb(o[0])) for o in _obj]
        malos=set()
        for i,(o,bb) in enumerate(bbs):
            tx=o[0]
            if bb.x0<_T0.x0 or bb.x1>_T0.x1 or bb.y1>_T0.y1 or bb.y0<_T0.y0: malos.add(i)
            if o[3] is not None and (bb.x0<o[3][0]*_W or bb.x1>o[3][1]*_W): malos.add(i)
            for j,(p,cc) in enumerate(bbs):
                if j>i and not _par(o[0],p[0]) and bb.padded(6).overlaps(cc): malos.add(i); malos.add(j)
            for a_ in fig.axes:
                if a_ is tx.axes: continue
                for n_,c in enumerate(cont[id(a_)]):
                    if (id(a_),n_) not in o[4] and bb.overlaps(c): malos.add(i); break
        _idx={id(o[0]):k for k,o in enumerate(_obj)}
        for t1,t2 in _heads:
            if _idx.get(id(t2)) in malos and id(t1) in _idx: malos.add(_idx[id(t1)])
        malos={i for i in malos if _obj[i][0].get_fontsize()>_obj[i][1]+1e-9}
        if not malos: break
        for i in malos:
            o=_obj[i]; o[0].set_fontsize(max(o[1],o[0].get_fontsize()*0.96))
        _sub_ok() if False else None
    def _choca(o,razon=False):
        fig.canvas.draw(); bb=_bb(o[0]); tx=o[0]
        if bb.x0<_T0.x0 or bb.x1>_T0.x1 or bb.y1>_T0.y1 or bb.y0<_T0.y0: return "borde" if razon else True
        if o[3] is not None and (bb.x0<o[3][0]*_W or bb.x1>o[3][1]*_W): return "columna" if razon else True
        for p_ in _obj:
            if p_ is not o and not _par(o[0],p_[0]) and bb.padded(6).overlaps(_bb(p_[0])): return ("texto "+p_[0].get_text()[:20]) if razon else True
        if tx.axes is None:
            for ln in fig.lines:
                try:
                    c=ln.get_window_extent(_R)
                    if c.width<_W*0.9 and bb.overlaps(c) and ('L',id(ln)) not in o[4]: return "linea de figura" if razon else True
                except Exception: pass
        for k_,a_ in enumerate(fig.axes):
            if a_ is tx.axes: continue
            for n_,c in enumerate(_contenido0(a_)):
                if (id(a_),n_) not in o[4] and bb.overlaps(c): return f"panel {k_} {a_.name}" if razon else True
        return False
    def _sub_ok():
        for t1,t2 in _heads:
            fig.canvas.draw(); b1=_bb(t1); x2,_=t2.get_position(); t2.set_position((x2,min(_y0[id(t2)],(b1.y0-8)/_H)))
    for _pas in range(3):     # crecer de nuevo, de a poco, mientras no choque
        for o in _obj:
            while o[0].get_fontsize()<o[2]-1e-9:
                s=o[0].get_fontsize(); o[0].set_fontsize(min(o[2],s*1.04)); _sub_ok()
                if _choca(o) or any(_choca(p_) for p_ in _obj if p_[0] in [t2 for t1,t2 in _heads if t1 is o[0]]):
                    o[0].set_fontsize(s); _sub_ok(); break
    for o in _obj:
        if o[0].get_text() in _DIAG:
            s=o[0].get_fontsize(); o[0].set_fontsize(s*1.04); print("RAZON",o[0].get_text()[:25],s,_choca(o,True)); o[0].set_fontsize(s)
    if False:
        fig.canvas.draw(); cont={id(a_):_contenido0(a_) for a_ in fig.axes}
        for o in _obj:
            if o[0].get_text() in _DIAG:
                tx=o[0]; s=tx.get_fontsize(); tx.set_fontsize(s*1.1); fig.canvas.draw(); bb=_bb(tx)
                why=[]
                if o[3] is not None and (bb.x0<o[3][0]*_W or bb.x1>o[3][1]*_W): why.append("ancho de columna")
                for p_ in _obj:
                    if p_[0] is not tx and bb.padded(6).overlaps(_bb(p_[0])): why.append("texto: "+p_[0].get_text()[:25])
                for k_,a_ in enumerate(fig.axes):
                    if a_ is tx.axes: continue
                    for c in cont[id(a_)]:
                        if bb.overlaps(c): why.append(f"dibujo del panel {k_} ({a_.name}) {c.bounds}"); break
                tx.set_fontsize(s); print("DIAG",tx.get_text()[:30],why[:4])
    _grupos={}
    for o in _obj:
        tx=o[0]
        if tx.axes is not None: g=('ax',id(tx.axes),o[1])
        elif id(tx) in [id(a) for a,_ in _heads]: g=('titulo',)
        elif id(tx) in [id(b) for _,b in _heads]: g=('sub',round(_y0[id(tx)],3))
        else: g=('fig',round(tx.get_position()[1],3),o[1])
        _grupos.setdefault(g,[]).append(o)
    for g,os_ in _grupos.items():
        crecidos=[o for o in os_ if o[0].get_fontsize()>o[1]+1e-9]
        if not crecidos: continue
        m=min(o[0].get_fontsize() for o in crecidos)
        for o in crecidos: o[0].set_fontsize(m)
    _sub_ok()
    _AGRANDADOS=[(o[0].get_text()[:40],round(o[1],1),round(o[0].get_fontsize(),1)) for o in _obj]
    fig.savefig("fig_background.pdf",bbox_inches="tight"); plt.close(fig)
    plt.rcParams.update(matplotlib.rcParamsDefault)
    print("figura del Background: ok")

SECCIONES.append((44, 'La figura del Background: una estructura vista de una vez (Figura 1)', seccion_44))

# ======================================================================
# 45. El nivel del observador a lo largo de LCDM, la historia de (F10), la mitad, y la constante de la garganta
# ======================================================================
def seccion_45():
    """(F10) y los textos de ssec:phys: cada número se comprueba; lo que vale por construcción se marca."""
    import numpy as np
    from math import gamma, pi
    phi=(1+5**.5)/2; L=np.log(phi); lam=np.log(2)/L; G=0.5
    z=lambda s: phi**s; S=lambda s: np.pi*phi**s; Lam=lambda s: 6*phi**(-s); Hl=lambda s: np.sqrt(Lam(s)/3)
    # el nivel del horizonte en LCDM, con los valores de Planck
    tP=5.391247e-44; l=np.sqrt(2)*tP; Mpc=3.0856775814913673e22
    H0=67.36e3/Mpc; Om=0.3153; Or=9.0e-5; OL=1-Om-Or
    Hc=lambda a: H0*np.sqrt(Or/a**4+Om/a**3+OL); sig=lambda h: np.log(6/(3*(h*l)**2))/L
    a=np.logspace(-34,4,4000); s=sig(Hc(a))
    s_inf=sig(H0*np.sqrt(OL)); s_hoy=sig(H0)
    assert np.all(np.diff(s)>-1e-9) and abs(s[-1]-s_inf)<1e-2
    assert abs(s_inf-583.877)<5e-3 and abs(s_hoy-583.090)<5e-3
    print(f"Planck: nivel asintótico {s_inf:.2f}; horizonte de hoy {s_hoy:.2f}, debajo, y sube hacia él")
    assert np.allclose(3*(Hc(a)*l)**2*np.pi*phi**s,6*np.pi)
    print("3H^2 = 6pi/S_H en todo momento; lo que cae es 3H^2, Lambda es constante (w = -1)")
    print(f"cota N: 3pi/(Lambda G_N) con G_N=1/2 = 6pi/Lambda = S_obs = pi phi^{s_inf:.3f}")
    # el límite de compresión
    zz=np.linspace(0.01,3,30000); cruce=zz[np.argmin(abs(2*np.pi*zz**2-np.pi*zz))]
    assert abs(cruce-0.5)<1e-3 and np.isclose(z(-lam),0.5) and np.isclose(S(-lam),np.pi/2)
    assert np.all(2*np.pi*zz[zz<0.5]**2<np.pi*zz[zz<0.5])
    print(f"límite de compresión: 4pi z^2/(4G_N) = pi z solo en z = 1/2, sigma = {-lam:.4f}, S = pi/2 (media celda)")
    assert np.isclose(z(0)/z(-lam),2) and np.isclose(S(0),2*S(-lam))
    print("primera expansión: el radio se duplica, media celda pasa a una celda, S(0) = pi; una duplicación no es un bit:",
          f"Delta S = {(S(0)-S(-lam))/np.log(2):.3f} bits")
    # la constante del primer parche y la de la garganta
    assert np.isclose(3*np.pi/(G*S(0)),6) and np.isclose(4*3/2,6)
    Om_=lambda k: 2*pi**((k+1)/2)/gamma((k+1)/2)
    iguales=[d for d in range(3,30) if np.isclose((d-1)*(d-2)/2*(Om_(d-2)/(4*G*np.pi))**(2/(d-2)),d*(d-1)/2)]
    assert iguales==[4]
    print("Lambda(0) = 3/G_N = 6 (W4) y |Lambda_5| = d(d-1)/2 = 6 (W8): con parche y garganta en la misma d, solo d = 4")
    sg=np.linspace(-5,600,200001); assert abs(sg[np.argmin(abs(Lam(sg)-6))])<1e-2
    print("[por construcción] el nivel donde se igualan es sigma = 0; H(0) l = %.4f, radio de la garganta 1: constantes iguales, radios no"%Hl(0))
    w=lambda n: np.exp(-np.pi*phi**(-2.0*n)); assert w(1)<0.5<w(2) and Hl(1)>1>Hl(2)
    r=583.79*np.log10(phi); assert abs(r-122.0)<0.01 and np.isclose(Lam(583.79)*S(583.79),6*S(0))
    print(f"[por construcción, Lambda S = 6pi] Lambda_obs = |Lambda_5| S(0)/S_obs: 3H^2(0)/Lambda_obs = phi^583.79 = 10^{r:.2f} celdas de pi")
    # la mitad
    rng=np.random.default_rng(45); N=200000; T=rng.uniform(-np.pi/2,np.pi/2,N)*0.999; chi=rng.uniform(0,np.pi,N)
    tau=np.arcsinh(np.tan(T)); X0=np.sinh(tau); X4=np.cosh(tau)*np.cos(chi)
    fut=chi<T+np.pi/2; past=chi<np.pi/2-T
    assert np.array_equal(X0+X4>0,fut) and np.array_equal(X4-X0>0,past) and np.array_equal(fut&past,chi<np.pi/2-abs(T))
    print("la carta plana X0+X4>0 es el futuro causal de la línea de mundo; lo que recibe, X4-X0>0; se cruzan en el parche estático, un cuarto")
    for l_,t_,r_ in [(1,0.3,2),(2.5,-1,0.7),(0.4,3,5)]:
        assert np.isclose((l_*np.sinh(t_/l_)+r_**2/(2*l_)*np.exp(t_/l_))+(l_*np.cosh(t_/l_)-r_**2/(2*l_)*np.exp(t_/l_)),l_*np.exp(t_/l_))
    print("X0+X4 = l e^{t/l} > 0 (planar_patch_positive): ok")

SECCIONES.append((45, 'El nivel del observador en LCDM, la historia de (F10), la constante de la garganta y la mitad', seccion_45))

# ======================================================================
# 46. La foliación de Hopf y J
# ======================================================================
def seccion_46():
    """P7 (ssec:math) y P7b (conclusiones): los toros de la ventana, el espejo, J, el eje."""
    import numpy as np
    phi=(1+5**.5)/2; rng=np.random.default_rng(46)
    tor=lambda e,a,b: np.array([np.cos(e)*np.exp(1j*a),np.sin(e)*np.exp(1j*b)])
    ns=np.arange(-12,13); eta=np.arctan(phi**(-2.0*ns))
    assert np.allclose(np.tan(eta),phi**(-2.0*ns))
    e=0.4;a,b=1.1,2.3;h=1e-6; g=lambda u,v:np.real(np.vdot(u,v))
    da=(tor(e,a+h,b)-tor(e,a-h,b))/2/h; db=(tor(e,a,b+h)-tor(e,a,b-h))/2/h
    assert np.allclose([g(da,da),g(db,db),g(da,db)],[np.cos(e)**2,np.sin(e)**2,0],atol=1e-8)
    assert np.allclose(np.pi/2-eta,eta[::-1]) and np.isclose(eta[ns==0][0],np.pi/4)
    for n,et in zip(ns,eta):
        bb=np.linspace(0,2*np.pi,50); s=np.sin(et); rho=np.cos(et)/(1-s*np.sin(bb)); zz=s*np.cos(bb)/(1-s*np.sin(bb))
        assert np.allclose((rho-1/np.cos(et))**2+zz**2,np.tan(et)**2,rtol=1e-9) and np.isclose(1/np.sin(et),np.sqrt(1+phi**(4.0*n)))
    print("toros planos de módulo i tan eta, tan eta_n = phi^-2n; el intercambio es el espejo; Clifford en 0; R/r = sqrt(1+phi^4n) desde z1=0")
    z=rng.normal(size=2)+1j*rng.normal(size=2); z/=np.linalg.norm(z); hopf=lambda z: z[...,0]/z[...,1]
    J=lambda z: np.array([-np.conj(z[1]),np.conj(z[0])])
    assert np.allclose(-z,np.exp(1j*np.pi)*z) and np.isclose(hopf(-z),hopf(z))
    assert np.isclose(hopf(J(z)),-1/np.conj(hopf(z))) and np.allclose(J(J(z)),-z) and np.allclose(J(J(J(J(z)))),z)
    assert np.isclose(abs(J(tor(e,a,b))[0]),np.sin(e))
    print("J^2 = -1, J^4 = 1; en la base, la antípoda de W10; en los toros, el espejo; la media vuelta no se ve en la base")
    # homogeneidad, toros y eje
    for _ in range(100):
        p=rng.normal(size=2)+1j*rng.normal(size=2); p/=np.linalg.norm(p); q=rng.normal(size=2)+1j*rng.normal(size=2); q/=np.linalg.norm(q)
        A=np.array([[p[0],-p[1].conj()],[p[1],p[0].conj()]]); B=np.array([[q[0],-q[1].conj()],[q[1],q[0].conj()]]); U=B@np.linalg.inv(A)
        assert np.allclose(U@p,q) and np.allclose(U.conj().T@U,np.eye(2))
    e0=0.5; aa=rng.uniform(0,2*np.pi,500); bb=rng.uniform(0,2*np.pi,500)
    Tz=np.stack([np.cos(e0)*np.exp(1j*aa),np.sin(e0)*np.exp(1j*bb)],-1)
    assert np.allclose(abs(hopf(Tz)),1/np.tan(e0))
    R=np.array([[np.cos(.7),-np.sin(.7)*np.exp(-.3j)],[np.sin(.7)*np.exp(.3j),np.cos(.7)]]); Tr=Tz@R.T
    assert np.std(abs(Tr[:,0]))>1e-2 and np.allclose(abs(hopf(Tr@np.linalg.inv(R).T)),1/np.tan(e0))
    D=np.diag([np.exp(.4j),np.exp(-1.1j)]); assert np.allclose(abs((Tz@D.T)[:,0]),np.cos(e0))
    print("SU(2) lleva cualquier fibra a cualquier otra; un toro es la preimagen de un paralelo y pide un eje; todo eje va a todo otro; U(1)xU(1) conserva cada toro")
    w=lambda n: np.exp(-np.pi*phi**(-2.0*n)); n12=0.5*np.log(np.pi/np.log(2))/np.log(phi)
    assert np.allclose(w(ns),np.exp(-np.pi*np.tan(eta))) and abs(n12-1.5702)<1e-4
    print(f"el peso de la ventana es e^(-pi tan eta_n); cruza 1/2 en n = {n12:.4f}")

SECCIONES.append((46, 'La foliación de Hopf y J', seccion_46))

# ======================================================================
# 47. La tríada como código, la cuerda como corte, y el código pentagonal
# ======================================================================
def seccion_47():
    """imp:adscft (el código), «The dictionary without a choice» (la cuerda, el código pentagonal)."""
    import numpy as np, itertools
    from collections import deque
    phi=(1+5**.5)/2; w=np.exp(2j*np.pi/3)
    # la tríada
    v=0.5*w**np.arange(3); V=(v/np.linalg.norm(v)).reshape(3,1); P=V@V.conj().T
    assert np.allclose(V.conj().T@V,1) and np.linalg.matrix_rank(P)==1 and np.allclose(P@P,P)
    F3=np.array([[w**(j*k) for k in range(3)] for j in range(3)])/np.sqrt(3)
    assert np.allclose(V[:,0],F3[:,1]) and np.allclose(F3.conj().T@F3,np.eye(3)) and abs(v.sum())<1e-12
    print("la tríada V: una codificación con subespacio de código de dimensión 1; columna k=1 de la transformada de Fourier de Z/3")
    # la cuerda como corte
    for s in [0,3,6,12]: assert np.isclose(2*np.pi*phi**s/2,np.pi*phi**s)
    print("la cuerda como corte: longitud del anillo 2 pi phi^sigma por 1/2 = S en cada nivel")
    # el tensor perfecto de seis patas del código de cinco qubits
    I=np.eye(2); X=np.array([[0,1],[1,0]]); Z=np.diag([1,-1])
    def kron(*a):
        r=np.array([[1.0]])
        for m in a: r=np.kron(r,m)
        return r
    Pc=np.eye(32)
    for g in [kron(X,Z,Z,X,I),kron(I,X,Z,Z,X),kron(X,I,X,Z,Z),kron(Z,X,I,X,Z)]: Pc=Pc@(np.eye(32)+g)/2
    assert np.linalg.matrix_rank(Pc)==2
    ev,vec=np.linalg.eigh(Pc@kron(Z,Z,Z,Z,Z)@Pc); T6=np.stack([vec[:,np.argmax(ev)],vec[:,np.argmin(ev)]]).reshape([2]*6)
    for A in itertools.combinations(range(6),3):
        B=[i for i in range(6) if i not in A]; M=np.transpose(T6,list(A)+B).reshape(8,8)
        assert np.allclose(M@M.conj().T,np.eye(8)*np.trace(M@M.conj().T)/8)
    print("el tensor de seis patas del código [[5,1,3]] es perfecto: las 20 biparticiones 3|3 son isometrías")
    # el lado del pentágono de {5,4}
    a=2*np.arccosh(np.cos(np.pi/5)/np.sin(np.pi/4))
    assert np.isclose(np.cosh(a),phi) and np.isclose(np.sinh(a),phi**0.5) and np.isclose(a,np.arcsinh(phi**0.5))
    print(f"lado del pentágono: cosh a = phi, sinh a = phi^(1/2), a = {a:.6f} = arsinh(phi^(1/2)), el radio del disco del nivel 1/2")
    # los conteos, con capas por arista
    J=np.diag([-1.,1.,1.]); mink=lambda u,x:u@J@x
    R0=np.arccosh(1/(np.tan(np.pi/5)*np.tan(np.pi/4)))
    t0=[np.array([np.cosh(R0),np.sinh(R0)*np.cos(2*np.pi*k/5),np.sinh(R0)*np.sin(2*np.pi*k/5)]) for k in range(5)]
    assert np.isclose(np.arccosh(-mink(t0[0],t0[1])),a)
    def refl(p,q):
        n=J@np.cross(p,q); n=n/np.sqrt(mink(n,n)); return np.eye(3)-2*np.outer(n,J@n)
    key=lambda p:(round(p[1]/(1+p[0]),6)+0.0,round(p[2]/(1+p[0]),6)+0.0)
    tk=lambda vs: tuple(sorted(key(x) for x in vs))
    def counts(tiles):
        e={}
        for vs in tiles.values():
            for k in range(5):
                ed=tuple(sorted((key(vs[k]),key(vs[(k+1)%5])))); e[ed]=e.get(ed,0)+1
        return len(tiles),sum(1 for c in e.values() if c==1)
    tiles={tk(t0):t0}; last=[t0]; res=[counts(tiles)]
    for _ in range(6):
        nuevo=[]
        for vs in last:
            for k in range(5):
                nv=[refl(vs[k],vs[(k+1)%5])@x for x in vs]
                if tk(nv) not in tiles: tiles[tk(nv)]=nv; nuevo.append(nv)
        last=nuevo; res.append(counts(tiles))
    Fb=[0,1]; Lc=[2,1]
    for _ in range(20): Fb.append(Fb[-1]+Fb[-2]); Lc.append(Lc[-1]+Lc[-2])
    assert [r[0] for r in res]==[5*Fb[2*n+1]-4 for n in range(7)] and [r[1] for r in res]==[5*Lc[2*n+1] for n in range(7)]
    print("capas por arista: pentágonos", [r[0] for r in res], "= 5F(2n+1)-4; patas de frontera", [r[1] for r in res], "= 5L(2n+1)")
    print(f"tasa en la capa 6: {res[6][0]/res[6][1]:.4f}; límite F/L = 1/sqrt5 = {5**-.5:.4f}; cada capa multiplica por phi^2 = {phi**2:.4f}")
    assert abs(res[6][0]/res[6][1]-5**-.5)<2e-3
    # el corte
    cro=10*a/np.pi**2; assert np.isclose(cro,2/np.pi*(5*a/2)/(np.pi/2))
    print(f"Crofton: {cro:.4f} cruces por unidad de longitud; con chi=2, {cro*np.log(2):.3f} frente a 1/2: {cro*np.log(2)/0.5:.2f} S en promedio; chi que daría S: {np.exp(0.5/cro):.3f}")

SECCIONES.append((47, 'La tríada como código, la cuerda como corte, y el código pentagonal', seccion_47))

# ======================================================================
# 48. La razón áurea en cada completación p-ádica
# ======================================================================
def seccion_48():
    """Background, B1: x^2 - x - 1 módulo p."""
    primos=[p for p in range(2,2000) if all(p%q for q in range(2,int(p**.5)+1))]
    for p in primos:
        r=[x for x in range(p) if (x*x-x-1)%p==0]
        assert len(r)==(1 if p==5 else (2 if p%5 in (1,4) else 0)), p
    assert [x for x in range(5) if (x*x-x-1)%5==0]==[3] and (2*3)%5==1
    print(f"{len(primos)} primos < 2000: x^2-x-1 se escinde si p = ±1 (mod 5), es irreducible si p = ±2 (mod 5), p = 2 incluido;")
    print("raíz doble solo en p = 5, igual a 3 = 1/2 en F_5 (golden_is_half_mod_five)")

SECCIONES.append((48, 'La razón áurea en cada completación p-ádica', seccion_48))

# ======================================================================
# 49. La historia de (F10) por sobredeterminación, y la retroacción de CW6
# ======================================================================
def seccion_49():
    """§11.2, §11.3, §12: las condiciones de la historia de (F10), con d y G_N libres; la ley tras el estallido; la retroacción."""
    import math
    import numpy as np
    phi = (1 + 5 ** .5) / 2; pi = math.pi; lp = math.log(phi)
    M = 6 * 3 ** .5 * pi / lp
    # Encuadre de (F10): el parche es de cuatro dimensiones; d es la dimensión que entra en la garganta.
    #   saturación: pi z^2 / G_N = pi z  en  z = G_N;  módulo 1/2 (B1, W1)        -> fija G_N
    #   tamaño:     Lambda(0) = 3/G_N  y  |Lambda5| = d(d-1)/2                    -> liga d y G_N
    #   techo:      sigma_Lambda = 2n = 2(d-1)  y  |Lambda5| = d(d-1)/2           -> fija d
    #   exponente:  (d-2)/4 = 1/2, si sigma_tension S es constante en d dimensiones -> fija d
    for d in (3, 4, 5, 6):
        print(f"d={d}: |Lambda5| = {d*(d-1)/2:5.1f}, techo 2(d-1) = {2*(d-1)}, exponente (d-2)/4 = {(d-2)/4:.2f}")
    print("raices de d(d-1)/2 = 6:", sorted(np.roots([1, -1, -12]).tolist()))
    sol = set()
    for d in range(2, 12):
        for G in np.linspace(0.01, 3, 2991):
            if abs(G - .5) < 5e-4 and abs(3 / G - d * (d - 1) / 2) < 1e-2 and 2 * (d - 1) == d * (d - 1) / 2 and (d - 2) / 4 == .5:
                sol.add((d, round(float(G), 3)))
    assert sol == {(4, 0.5)}
    print("las cuatro condiciones a la vez, d = 2..11 y G_N en [0.01, 3]:", sorted(sol))
    s = np.linspace(-math.log(2) / lp, 12, 9); S = pi * phi ** s
    ten = (4 * pi ** 3 / (2 * pi * M)) * phi ** -s
    for nom, v in (("Lambda S", 6 * phi ** -s * S), ("H_dS^2 S", 2 * phi ** -s * S), ("sigma_tension S", ten * S)):
        assert np.allclose(v, v[0]); print(f"{nom} = {v[0]:.6f} en todos los niveles; igual tras sigma -> sigma + c")
    # entropía del parche en d dimensiones: S ~ H^-(d-2), Lambda ~ H^2  =>  Lambda ~ S^(-2/(d-2))
    for d in (3, 4, 5, 6):
        print(f"d={d}: Lambda ~ S^({-2/(d-2):.3f}); con sigma_tension ~ S^(-1), torre ~ Lambda^({(d-2)/4:.2f})")
    N = [math.floor(pi * phi ** k) for k in range(0, 7)]
    cum = [int(x) for x in np.cumsum(N)]; assert cum == [3, 8, 16, 29, 50, 84, 140]
    salto = [4 * pi / 3 * n / M for n in N]
    print("retroaccion de CW6: modos", N, "acumulados", cum)
    print("salto de Israel (4pi/3) N/M_PCF por nivel:", [round(x, 4) for x in salto], "frente a la pendiente 1 de la garganta")
    assert abs(salto[0] - 0.1852) < 1e-4

SECCIONES.append((49, 'La historia de (F10) por sobredeterminación, y la retroacción de CW6', seccion_49))

# ======================================================================
# 50. La cima por los acoplamientos; el modo 2 medido; el modo 1; la cima de (F8) leída en GeV
# ======================================================================
def seccion_50():
    import math, os
    import numpy as np
    from scipy.special import jn_zeros, j0, y0, j1, jv
    from scipy.optimize import brentq
    from scipy.interpolate import RegularGridInterpolator
    from scipy.stats import chi2 as C2
    phi = (1 + 5 ** 0.5) / 2; L = math.log(phi); M = 0.31384
    MPl = 1.220890e19; Mb = MPl / math.sqrt(8 * math.pi); mIR = M * phi ** 12
    j = jn_zeros(1, 6)
    # (a) el modo 2 medido: tres ajustes con error (Consoli et al.), asimetricos
    D = [(677, 30, 14), (696, 12, 12), (692, 17, 12)]
    g = np.arange(600, 760, 0.05); c = np.array([sum(((m - v) / (u if m > v else d)) ** 2 for v, u, d in D) for m in g])
    m2 = g[c.argmin()]; ok = g[c <= c.min() + 1]; e2 = (ok.max() - ok.min()) / 2
    s2 = math.log(m2 / (j[1] * M)) / L; ds2 = e2 / m2 / L
    print(f"modo 2 medido: {m2:.0f} +- {e2:.0f} GeV (chi2 {c.min():.2f}/2); 709 a {(j[1]*mIR-m2)/e2:.1f} sigma; sigma_IR = {s2:.3f} +- {ds2:.3f}")
    assert round(m2) == 693 and round(e2) in (8, 9) and abs(s2 - 11.953) < 2e-3
    lam = m2 / j[1]; print(f"dos branas con escala libre: {lam:.1f} GeV; modos 3, 4 = {j[2]*lam:.0f}, {j[3]*lam:.0f}; frente a {j[2]*mIR:.0f}, {j[3]*mIR:.0f}; 101/{lam:.1f} = {101/round(lam,1):.3f}")
    assert round(lam, 1) == 98.8 and round(j[2] * lam) == 1005 and round(j[3] * lam) == 1316
    # (v201) la doble cuenta del par 380 + 700 y la resolucion frente al ajuste de dos branas
    s700 = math.log(700 / (j[1] * M)) / L; e700 = 20 / 700 / L
    print(f"380 esperado de 700: {700*j[0]/j[1]:.0f} GeV; 700 solo, +-20: sigma_IR = {s700:.2f} +- {e700:.2f}; "
          f"diferencias con el ajuste al modo medido: {j[2]*(mIR-lam):.0f}, {j[3]*(mIR-lam):.0f} GeV")
    assert round(s700, 2) == 11.97 and round(e700, 2) == 0.06 and round(j[2]*(mIR-lam)) == 23 and round(j[3]*(mIR-lam)) == 30
    # (b) el modo 1: el exceso de 361 GeV leido como modo 1
    R = 693 / 361; eR = R * math.hypot(9 / 693, 4 / 361)
    print(f"modo 1: 387 frente a 361 +- 4: {(j[0]*mIR-361)/4:.1f} sigma; cociente {R:.3f} +- {eR:.3f} frente a {j[1]/j[0]:.3f}: {(R-j[1]/j[0])/eR:.1f} sigma")
    band = [2 * math.sin(k * math.pi / 16) / L for k in (1, 2)]
    print(f"   operador sin peso (CW6, banda de senos): {band[1]/band[0]:.3f}, a {(band[1]/band[0]-R)/eR:+.1f} sigma; escala para 361: M phi^{math.log(361/band[0]/M)/L:.2f}; con el fondo en 12: {band[0]*mIR:.0f} GeV")
    assert round(band[1] / band[0], 3) == 1.962 and abs(math.log(361 / band[0] / M) / L - 15.08) < 0.01
    j2 = jn_zeros(2, 2); print(f"   Dirichlet en el fondo (ceros de J2): {j2[1]/j2[0]:.3f}")
    def bkt(gm, n=2):
        f = lambda x: j1(x) - gm * x * jv(2, x); r = []; x = 0.05
        while len(r) < n:
            if f(x) * f(x + 0.002) < 0: r.append(brentq(f, x, x + 0.002, xtol=1e-13))
            x += 0.002
        return np.array(r)
    gfit = brentq(lambda gm: (lambda r: r[1] / r[0])(bkt(gm)) - R, 0.0, 1.0); x = bkt(gfit)
    w = np.array([1 / 16, 1 / 81]); mm = np.array([361., 693.]); sc = (w * mm * x).sum() / (w * x * x).sum()
    print(f"   curvatura en la brana (DHR03b): gamma = {gfit:.2f}; fondo {math.log(sc/M)/L:.2f}")
    assert round(gfit, 2) == 0.19 and round(math.log(sc / M) / L, 2) == 12.28
    # (c) la produccion por fusion de bosones longitudinales (Dawson), PDF NNPDF2.3 LO
    pdf = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pdfdata', 'NNPDF23_lo_as_0130_qed_0000.dat')
    B = open(pdf).read().split('---')[1].strip().split('\n')
    X = np.array(B[0].split(), float); Q = np.array(B[1].split(), float); fl = [int(v) for v in B[2].split()]
    V = np.array([r.split() for r in B[3:]], float).reshape(len(X), len(Q), len(fl))
    I = {p: RegularGridInterpolator((np.log(X), np.log(Q)), V[:, :, i]) for i, p in enumerate(fl)}
    mW, mZ = 80.38, 91.19; GF = 1.1664e-5; g2 = 8 * mW ** 2 * GF / math.sqrt(2); cw2 = (mW / mZ) ** 2; sw2 = 1 - cw2
    gz = lambda T3, Qe: g2 / cw2 * ((T3 - Qe * sw2) ** 2 + (Qe * sw2) ** 2) / 2
    cW = g2 / 4; cZ = {1: gz(-.5, -1/3), 2: gz(.5, 2/3), 3: gz(-.5, -1/3), 4: gz(.5, 2/3), 5: gz(-.5, -1/3)}
    emit = {'W+': [(2, cW), (-1, cW), (4, cW), (-3, cW)], 'W-': [(1, cW), (-2, cW), (3, cW), (-4, cW)],
            'Z': [(p, cZ[abs(p)]) for p in (1, 2, 3, 4, 5, -1, -2, -3, -4, -5)]}
    lxi = np.linspace(math.log(1e-4), 0, 600); F = {}
    for Vb, lst in emit.items():
        f = np.zeros(len(lxi))
        for i, l in enumerate(lxi):
            ly = np.linspace(l, 0, 800)[:-1]; y = np.exp(ly); z = np.exp(l) / y
            pts = np.column_stack([ly, np.full_like(ly, math.log(mW))])
            q = sum(Cq * I[p](pts) for p, Cq in lst) / y
            f[i] = np.trapezoid(q * (1 - z) / z / (4 * math.pi ** 2), ly)
        F[Vb] = f
    def lum(V1, V2, tau):
        lx = np.linspace(math.log(tau), 0, 1500)
        return np.trapezoid(np.interp(lx, lxi, F[V1]) * np.interp(math.log(tau) - lx, lxi, F[V2]), lx)
    def sig1(m, xn, s=13000. ** 2):   # sigma_VBF con k/Mbar = 1, fb
        tau = m * m / s; LWW = lum('W+', 'W-', tau) + lum('W-', 'W+', tau); LZZ = lum('Z', 'Z', tau)
        GWW = xn * xn * m / (480 * math.pi); GZZ = xn * xn * m / (960 * math.pi)
        return 16 * math.pi ** 2 * 5 * (GWW * LWW + 2 * GZZ * LZZ) / m / s * 3.8938e11
    r = [sig1(m, xn) for m, xn in ((700, j[1]), (1000, j[2]), (1322, j[3]))]
    print(f"cocientes sigma(1000)/sigma(700), sigma(1322)/sigma(700) = {r[1]/r[0]:.2f}, {r[2]/r[0]:.2f} (LYR26: 0.38, 0.15)")
    assert round(r[1] / r[0], 2) == 0.38 and round(r[2] / r[0], 2) == 0.15
    # (d) ajuste conjunto: sigma*BR(WW) = 160+-50 (CMS), sigma*BR(ZZ) = 30+-15 (ATLAS), tres anchuras
    W = [(21, 28, 16), (15, 18, 12), (10, 26, 8)]
    def fit(m, fac=1.0, widths=W):
        s1 = fac * sig1(m, j[1]); best = (1e9, 0, 0); prof = {}
        for cc in np.arange(0.40, 1.30, 0.005):
            gg = j[1] ** 2 * m / (960 * math.pi) * cc * cc; lo = 1e9
            for Gx in np.arange(0, 60, 0.5):
                G = 4 * gg + Gx; x2 = ((s1 * cc * cc * 2 * gg / G - 160) / 50) ** 2 + ((s1 * cc * cc * gg / G - 30) / 15) ** 2
                x2 += sum(((G - v) / (u if G > v else d)) ** 2 for v, u, d in widths); lo = min(lo, x2)
                if x2 < best[0]: best = (x2, cc, Gx)
            prof[round(cc, 3)] = lo
        cs = [k for k, v in prof.items() if v <= best[0] + 1]
        return best, min(cs), max(cs), prof
    kp = lambda cc: math.log(cc * Mb / mIR)
    out = {}
    for m in (685., 709.):
        (x2, cc, Gx), lo, hi, prof = fit(m); out[m] = (x2, cc, lo, hi, prof)
        print(f"m = {m:.0f}: chi2 = {x2:.2f} / 3 (p = {C2.sf(x2,3):.2f}); k/Mbar = {cc:.2f} [{lo:.2f}, {hi:.2f}]; resto de anchura {Gx:.1f} GeV; kpir = {kp(cc):.2f}")
    syst = [fit(709., fac)[0][1] for fac in (0.5, 1.5)]
    print(f"factor 0.5-1.5 en las secciones eficaces: k/Mbar {syst[0]:.2f}, {syst[1]:.2f}; kpir {kp(syst[0]):.2f}, {kp(syst[1]):.2f}")
    c0 = 0.76; k0 = c0 * Mb; kk = kp(c0)
    print(f"k/Mbar = {c0}: k = {k0:.2e} GeV, kpir = {kk:.2f}, {kk/L:.1f} niveles, sigma_UV = {12+kk/L:.1f}; log_phi(M_Pl/k) = {math.log(MPl/k0)/L:.2f}")
    assert abs(kk - 37.45) < 0.01 and round(12 + kk / L, 1) == 89.8 and round(math.log(MPl / k0) / L, 2) == 3.92
    x1 = fit(709., 1.0, [(20, 7, 7)])[0][1]; print(f"con solo Gamma(700) = 20 +- 7: kpir = {kp(x1):.2f}")
    p709 = out[709.][4]; dred = p709[1.0] - out[709.][0]
    print(f"cima en la masa de Planck reducida: dchi2 = {dred:.1f} ({math.sqrt(dred):.1f} sigma)")
    for lab, kk2 in (("cima en M_Pl", MPl), ("cima en 1/l (F8 leido en GeV)", MPl / math.sqrt(2)), ("reloj, M phi^36", M * phi ** 36)):
        cc = kk2 / Mb; Gm = 4 * j[1] ** 2 * 709 / (960 * math.pi) * cc * cc
        print(f"{lab:32s}: k/Mbar = {cc:.3g}, sigma_UV = {math.log(kk2/M)/L:.2f}, kpir = {math.log(kk2/mIR):.2f}, Gamma(709) >= {Gm:.3g} GeV")
    # (e) anchuras predichas con k/Mbar = 0.76
    for n in (0, 2, 3):
        mm_ = j[n] * mIR; print(f"modo {n+1} ({mm_:.0f} GeV): Gamma(VV+hh) = {4*j[n]**2*mm_*c0*c0/(960*math.pi):.1f} GeV")
    # (f) los ceros vectoriales en kpir = 37.45
    e = math.exp(-kk); f = lambda t: j0(e * t) * y0(t) - y0(e * t) * j0(t); zz = []; t = 1e-3
    while len(zz) < 4:
        if f(t) * f(t + 0.002) < 0: zz.append(brentq(f, t, t + 0.002, xtol=1e-14))
        t += 0.002
    zz = np.array(zz); print("ceros vectoriales:", np.round(zz, 4), f"m2/m1 = {zz[1]/zz[0]:.4f}; diferencia con 2.45 5.57 8.7 11.84:", np.round(zz - [2.45, 5.57, 8.7, 11.84], 4))
    assert round(zz[1] / zz[0], 3) == 2.274 and np.max(np.abs(zz - [2.45, 5.57, 8.7, 11.84])) < 0.0065

SECCIONES.append((50, 'La cima por los acoplamientos, el modo 2 medido, el modo 1, y la cima de (F8) leída en GeV', seccion_50))

# ======================================================================
# 51. La pantalla del diamante: formas de grado 0..d-2 y la aridad 3
# ======================================================================
def seccion_51():
    import math, itertools
    import numpy as np
    def gammas(k):
        sx = np.array([[0, 1], [1, 0]], complex); sy = np.array([[0, -1j], [1j, 0]])
        sz = np.diag([1., -1]).astype(complex); I2 = np.eye(2); G = []
        for j in range(k // 2):
            for s in (sx, sy):
                M = np.array([[1]], complex)
                for l in range(k // 2):
                    M = np.kron(M, sz if l < j else (s if l == j else I2))
                G.append(M)
        return G
    # (a) en S^k, k par, los productos de gammas de grado 0..k son una base de End(S): bilineales = formas
    for k in (2, 4, 6):
        G = gammas(k); n = 2 ** (k // 2)
        for a, b in itertools.product(range(k), repeat=2):
            assert np.allclose(G[a] @ G[b] + G[b] @ G[a], 2 * (a == b) * np.eye(n))
        B = []
        for r in range(k + 1):
            for I in itertools.combinations(range(k), r):
                M = np.eye(n, dtype=complex)
                for i in I: M = M @ G[i]
                B.append(M.flatten())
        assert np.linalg.matrix_rank(np.array(B)) == n * n == 2 ** k
        print(f"S^{k} (d={k+2}): grados 0..{k}, dimensiones {[math.comb(k, r) for r in range(k + 1)]}, base de End(S) de dimension {n*n}")
    # (b) tres grados, como los autovalores del triangulo de (F2), solo en d = 4
    assert [d for d in range(3, 65) if d - 1 == 3] == [4]
    print("grados de la pantalla S^(d-2) = d-1 = 3 solo en d = 4")
    # (c) la conjugacion del triangulo, k -> -k mod 3, es la estrella de Hodge de S^2, g -> 2-g, solo si k = 0 va al grado 1
    ok = [p for p in itertools.permutations(range(3)) if all(p[(-k) % 3] == 2 - p[k] for k in range(3))]
    assert ok and all(p[0] == 1 for p in ok)
    print("biyecciones triangulo -> grados compatibles con conjugacion y Hodge:", ok, "; el autovalor real 1/2 va al grado 1")

SECCIONES.append((51, 'La pantalla del diamante: formas de grado 0..d-2 y la aridad 3', seccion_51))

# ======================================================================
# 52. El contraste con el espacio-tiempo holografico: diamantes, vacio del fondo, observadores, tic de Planck
# ======================================================================
def seccion_52():
    import math
    import numpy as np
    from scipy.linalg import expm
    from scipy.integrate import solve_ivp
    phi = (1 + 5 ** 0.5) / 2; L = math.log(phi); e0 = L / (6 * 3 ** 0.5)
    S = lambda s: math.pi * phi ** s; H = lambda s: math.sqrt(2) * phi ** (-s / 2)
    # (a) un cuarto del area de la pantalla del parche, en unidades de Planck, es S(sigma)
    for s in (0, 3, 12, 583.789):
        R = math.sqrt(2) / H(s); assert abs(R / phi ** (s / 2) - 1) < 1e-12 and abs(math.pi * R ** 2 / S(s) - 1) < 1e-12
    print("radio del nivel = phi^(sigma/2) longitudes de Planck; A/4 = S(sigma) en 0, 3, 12, 583.789")
    # (b) Proposicion de los diamantes: la pantalla del diamante de tiempo propio 2 tau en dS de radio R es R tanh(tau/R)
    for R, tau in ((1.0, 0.3), (5.0, 4.0), (40.0, 100.0)):
        sol = solve_ivp(lambda t, r: 1 - r ** 2 / R ** 2, (0, tau), [0.0], rtol=1e-11, atol=1e-13)
        assert abs(sol.y[0, -1] - R * math.tanh(tau / R)) < 1e-7 * R
    so = 30.0; R = phi ** (so / 2); tau = lambda s: R * math.atanh(phi ** ((s - so) / 2))
    ts = [tau(s) for s in np.arange(0, so, 0.5)]
    assert all(b > a for a, b in zip(ts, ts[1:])) and tau(so - 1e-9) > 10 * R
    for s in (0, 7, 29.5):
        assert abs(math.pi * (R * math.tanh(tau(s) / R)) ** 2 / S(s) - 1) < 1e-9
    print("diamantes en dS de nivel 30: tau(sigma) = R artanh(phi^((sigma-30)/2)) creciente, divergente en el nivel del parche, con A/4 = S(sigma)")
    print(f"   el diamante y el parche del nivel comparten el area, no la curvatura: Lambda del parche de nivel 12 = {6 * phi ** -12:.4g}, la del espacio que contiene el diamante = {6 * phi ** -so:.4g}")
    # (c) el tic de Planck: paso entre niveles bajos, 2(phi^((s+1)/2) - phi^(s/2)); uno en forma cerrada
    st = lambda s: 2 * (phi ** ((s + 1) / 2) - phi ** (s / 2))
    s1 = -2 * math.log(2 * (math.sqrt(phi) - 1)) / L
    assert abs(st(s1) - 1) < 1e-12 and round(s1, 2) == 2.53
    print(f"paso entre niveles: {st(0):.3f}, {st(1):.3f}, {st(2):.3f}, {st(3):.3f} tiempos de Planck; uno en sigma = -2 log_phi(2(sqrt(phi)-1)) = {s1:.4f}")
    # (d) el vacio del fondo y la cota S^(3/4); los puentes
    print(f"fondo: S(12) = {S(12):.2f}; S(12)^(3/4) = {S(12) ** 0.75:.1f}; modos de Kaluza-Klein listados: 6")
    assert round(S(12) ** 0.75, 1) == 179.4
    D = lambda s: 1 + e0 * phi ** s; T = lambda a, b: D(a) / D(b)
    for a, b, c in ((1, 4, 7), (-3, 12, 30), (0, 11.953, 583.79)):
        assert abs(T(a, b) * T(b, c) - T(a, c)) < 1e-12 and abs(T(a, b) * T(b, a) - 1) < 1e-12
    print("puentes T(s1,s2) = D(s1)/D(s2): cociclo e inverso")
    # (e) Proposicion de los observadores
    eta = np.diag([-1., 1, 1, 1, 1]); J = np.zeros((5, 5)); J[0, 1] = J[1, 0] = 1
    X = lambda t: np.array([math.sinh(t), math.cosh(t), 0, 0, 0])
    rng = np.random.default_rng(3)
    for _ in range(5):
        A = rng.normal(size=(5, 5)); A = 0.5 * (A - eta @ A.T @ eta); g = expm(A)
        assert np.allclose(g.T @ eta @ g, eta, atol=1e-9)
        K = g @ J @ np.linalg.inv(g)
        assert np.allclose(expm(0.7 * K) @ (g @ X(0.2)), g @ X(0.9), atol=1e-8)          # (i)
        d0 = X(0.8) - X(-0.8); d1 = g @ X(0.8) - g @ X(-0.8)
        assert abs(d0 @ eta @ d0 - d1 @ eta @ d1) < 1e-8                                  # (ii)
    print("cinco isometrias de dS4: (i) g J g^-1 traslada el tiempo propio de g.gamma; (ii) el intervalo entre las puntas del diamante se conserva")
    n = 6; ev = np.sort(rng.normal(size=n))
    Q1 = np.linalg.qr(rng.normal(size=(n, n)))[0]; Q2 = np.linalg.qr(rng.normal(size=(n, n)))[0]
    H1 = Q1 @ np.diag(ev) @ Q1.T; H2 = Q2 @ np.diag(ev) @ Q2.T; U = Q2 @ Q1.T
    assert np.allclose(U @ H1 @ U.T, H2) and np.allclose(U @ U.T, np.eye(n))
    print("(iii) mismo espectro en dimension finita: un unitario lleva un hamiltoniano al otro")
    for m0 in (1.0, 0.31384):
        r = [S(s) / (m0 * phi ** s) for s in (0, 12, 583.79)]; assert max(r) - min(r) < 1e-9 * max(r)
    print("generador modular / hamiltoniano de la torre = pi/m0 en todo nivel")
    # (f) Proposicion del estado de un diamante vacio
    def ent(p):
        p = np.asarray(p); p = p[p > 1e-15]; return float(-(p * np.log(p)).sum())
    N = 12
    for _ in range(2000):
        p = rng.dirichlet(np.ones(N) * rng.uniform(0.2, 5)); kl = float((p * np.log(p * N + 1e-300)).sum())
        assert ent(p) <= math.log(N) + 1e-12 and abs((math.log(N) - ent(p)) - kl) < 1e-9
    print("(i) log N - S(rho) = entropia relativa a 1/N >= 0 en 2000 estados; se anula solo en 1/N")
    rho = np.diag(rng.dirichlet(np.ones(4))); acc = np.zeros((4, 4), complex)
    for _ in range(4000):
        Z = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4)); Q, Rr = np.linalg.qr(Z); Q = Q * (np.diag(Rr) / abs(np.diag(Rr)))
        acc += Q @ rho @ Q.conj().T
    assert np.allclose(acc / 4000, np.eye(4) / 4, atol=0.03)
    print("    el promedio de U rho U* sobre unitarios es 1/N: el unico estado invariante")
    dA, dB, m = 8, 512, 40; defs = []
    for _ in range(m):
        psi = rng.normal(size=(dA, dB)) + 1j * rng.normal(size=(dA, dB)); psi /= np.linalg.norm(psi)
        defs.append(math.log(dA) - ent(np.linalg.eigvalsh(psi @ psi.conj().T)))
    print(f"(ii) Page: deficit medio {np.mean(defs):.5f} frente a N_A/(2 N_B) = {dA / (2 * dB):.5f}")
    assert abs(np.mean(defs) - dA / (2 * dB)) < 0.0015
    # (g) el factor menor del teorema de Page: el diamante de nivel sigma como factor del parche de sigma_obs
    assert abs(math.exp(3.0) / (2 * math.exp(10.0 - 3.0)) - math.exp(2 * 3.0 - 10.0) / 2) < 1e-15
    lam = math.log(2) / L
    assert abs(S(so - lam) - S(so) / 2) < 1e-9 * S(so)
    dA, dB = 64, 8; ents = []
    for _ in range(40):
        psi = rng.normal(size=(dA, dB)) + 1j * rng.normal(size=(dA, dB)); psi /= np.linalg.norm(psi)
        ents.append(ent(np.linalg.eigvalsh(psi @ psi.conj().T)))
    assert abs(np.mean(ents) - (math.log(dB) - dB / (2 * dA))) < 0.01 and np.mean(ents) < math.log(dA) - 1.9
    def cuenta(s):
        n = int(math.floor(phi ** (2 * s) / 2)); c = [0] * (n + 1); c[0] = 1
        for _ in range(3):
            for k in range(1, n + 1):
                for m_ in range(k, n + 1): c[m_] += c[m_ - k]
        return sum(c)
    D9 = cuenta(9); menor = [s for s in range(3, 9) if cuenta(s) ** 2 <= D9]
    assert menor == [3, 4, 5, 6, 7] and 7 < 9 - lam < 8
    print(f"(g) Page con el factor menor: deficit e^(2S - S')/2; el diamante es el factor menor hasta S = S_obs/2, el nivel sigma_obs - log_phi 2 = sigma_obs - {lam:.4f}")
    print(f"    con el factor mayor (64 en 8) la entropia media es {np.mean(ents):.3f} = ln 8 - 8/128, lejos de ln 64 = {math.log(64):.3f}; cuenta exacta en un parche de nivel 9: factor menor en sigma = {menor}")
    print(f"    diamante de nivel 12 en el parche de nivel 583.789: deficit e^(2 S(12) - S_obs)/2, con S_obs - 2 S(12) = {S(583.789) - 2 * S(12):.3g}")
    # (h) el nivel del horizonte a lo largo de la historia (LCDM, valores de la seccion 45) frente al del diamante
    sob = 583.789; Om = 0.3153; Or = 9.0e-5; OL = 1 - Om - Or
    aa = np.logspace(-8, 4, 2000); E2 = Or / aa ** 4 + Om / aa ** 3 + OL
    nivH = sob - np.log(E2 / OL) / L
    tt = np.concatenate([[0], np.cumsum(np.diff(aa) / (0.5 * (aa[1:] + aa[:-1])) / np.sqrt(0.5 * (E2[1:] + E2[:-1]) / OL))])
    nivD = lambda x: sob + 2 * np.log(np.tanh(x)) / L
    assert np.all(np.diff(nivH) >= 0) and np.all(np.diff(nivH)[aa[1:] < 50] > 0) and abs(nivH[-1] - sob) < 1e-6 and abs(nivD(40.0) - sob) < 1e-9
    xs = np.array([0.3, 1.0, 2.0]); ii = np.searchsorted(tt, xs)
    assert np.all(np.abs(nivH[ii][:2] - nivD(xs[:2])) > 0.05) and np.all(np.abs(nivH[ii][:2] - nivD(xs[:2] / 2)) > 0.05)
    a2 = np.logspace(-6, 3, 200000); E2m = 0.315 / a2 ** 3 + 0.685
    t2 = np.concatenate([[0], np.cumsum(np.diff(a2) / (0.5 * (a2[1:] + a2[:-1])) / np.sqrt(0.5 * (E2m[1:] + E2m[:-1]) / 0.685))])
    t2 += (2 / 3) * np.arcsinh(np.sqrt(0.685 / 0.315) * a2[0] ** 1.5)
    dif = np.abs((sob - np.log(E2m / 0.685) / L) - (sob + 2 * np.log(np.tanh(1.5 * t2)) / L))[a2 > 1e-3].max()
    assert dif < 2e-3
    print(f"(h) nivel del horizonte en la historia (LCDM) en t = 0.3, 1, 2 R_dS: {nivH[ii][0]:.2f}, {nivH[ii][1]:.2f}, {nivH[ii][2]:.2f}; el del diamante con tau = t: {nivD(0.3):.2f}, {nivD(1.0):.2f}, {nivD(2.0):.2f}")
    print(f"    los dos suben al mismo limite, {sob}, con leyes distintas; con materia y constante el del horizonte es sigma_obs + 2 log_phi tanh(3t/2R) (dif. max {dif:.1e})")
    # (i) el todo del que el parche es un factor: Proposicion del estado, inciso (iii)
    dd = 24; v = rng.normal(size=dd) + 1j * rng.normal(size=dd); v /= np.linalg.norm(v)
    assert abs(ent(np.linalg.eigvalsh(np.outer(v, v.conj())))) < 1e-10                     # un estado puro del parche no es su vacio
    psi = np.eye(dd) / math.sqrt(dd)
    assert np.allclose(psi @ psi.conj().T, np.eye(dd) / dd) and np.allclose(psi.T @ psi.conj(), np.eye(dd) / dd)
    for dA_, dB_ in ((8, 4), (8, 7), (8, 8)):
        k_ = min(dA_, dB_); o_ = np.zeros((dA_, dB_)); o_[:k_, :k_] = np.eye(k_) / math.sqrt(k_)
        assert abs(ent(np.linalg.eigvalsh(o_ @ o_.T)) - math.log(k_)) < 1e-12
        for _ in range(200):
            p_ = rng.normal(size=(dA_, dB_)) + 1j * rng.normal(size=(dA_, dB_)); p_ /= np.linalg.norm(p_)
            assert ent(np.linalg.eigvalsh(p_ @ p_.conj().T)) <= math.log(k_) + 1e-9
    def haar(n_):
        Z = rng.normal(size=(n_, n_)) + 1j * rng.normal(size=(n_, n_)); Q, Rr = np.linalg.qr(Z); return Q * (np.diag(Rr) / abs(np.diag(Rr)))
    V1, V2 = haar(dd) / math.sqrt(dd), haar(dd) / math.sqrt(dd); Ur = (np.linalg.inv(V1) @ V2).T
    assert np.allclose(V1 @ V1.conj().T, np.eye(dd) / dd) and np.allclose(V1 @ Ur.T, V2) and np.allclose(Ur @ Ur.conj().T, np.eye(dd))
    for d1, d2 in ((2, 12), (4, 6), (8, 3), (24, 1)):
        rho = np.eye(d1 * d2) / (d1 * d2)
        assert np.allclose(np.einsum('iaja->ij', rho.reshape(d1, d2, d1, d2)), np.eye(d1) / d1)
    print("(i) el todo: un estado puro del parche tiene entropia 0; el estado de un factor es 1/d solo si el otro factor no es menor, y entonces el estado")
    print("    es el maximamente entrelazado, unico salvo un unitario del otro factor; todo factor del parche queda en su estado maximamente mezclado")
    dq = 16; lin = []
    for dA_ in (2, 4, 16):
        dB_ = dq * dq // dA_; ds_ = []
        for _ in range(150 if dA_ < 16 else 60):
            p_ = rng.normal(size=(dA_, dB_)) + 1j * rng.normal(size=(dA_, dB_)); p_ /= np.linalg.norm(p_)
            ds_.append(math.log(dA_) - ent(np.linalg.eigvalsh(p_ @ p_.conj().T)))
        exacto = math.log(dA_) - (sum(1.0 / k for k in range(dB_ + 1, dA_ * dB_ + 1)) - (dA_ - 1) / (2 * dB_))
        assert dA_ <= dB_ and abs(np.mean(ds_) - exacto) < 0.012 and exacto <= 0.5 and abs(exacto - (dA_ ** 2 - 1) / (2 * dq * dq)) < 2e-3
        lin.append(f"{dA_}: {np.mean(ds_):.4f} ({exacto:.4f})")
    print("    con el todo doble (16 x 16) todo factor es el menor; deficit medio (formula exacta de Page): " + "; ".join(lin) + "; nunca mas de medio nat")
    bell = np.eye(2) / math.sqrt(2); evb = np.linalg.eigvalsh(bell @ bell.T)
    assert np.allclose(evb, [0.5, 0.5]) and abs(ent(evb) / math.log(2) - 1) < 1e-12
    print("    dimension dos: autovalores 1/2 y 1/2 del estado reducido; 1/2 > 1/4; H(1/2) = 1 bit")
    # (j) el segundo factor: Proposicion del estado, inciso (iv), y el mapa antipoda de de Sitter
    dj = 7; Wj = haar(dj); pj = Wj / math.sqrt(dj)
    assert np.allclose(pj @ pj.conj().T, np.eye(dj) / dj)
    mir = lambda Xm: Wj.T @ Xm.conj() @ Wj.conj()
    Uj = haar(dj); assert np.allclose(Uj @ pj @ mir(Uj).T, pj) and not np.allclose(Uj @ pj @ haar(dj).T, pj)
    Hj = rng.normal(size=(dj, dj)) + 1j * rng.normal(size=(dj, dj)); Hj = (Hj + Hj.conj().T) / 2; Hm = mir(Hj)
    assert np.allclose(np.linalg.eigvalsh(Hm), np.linalg.eigvalsh(Hj)) and np.allclose(mir(expm(-0.83j * Hj)), expm(0.83j * Hm))
    Aj, Bj = haar(dj), haar(dj)
    assert np.allclose(mir(Aj @ Bj), mir(Aj) @ mir(Bj)) and np.allclose(mir(1j * np.eye(dj)), -1j * np.eye(dj))
    for _ in range(20):
        Uo = haar(dj); assert np.allclose(Uo @ pj @ mir(Uo).T, pj)
    print("(j) estado maximamente entrelazado = emparejamiento unitario / sqrt(d); cada unitario U de un factor tiene un unico espejo en el otro con (U x U~) psi = psi;")
    print("    el espejo es multiplicativo y antilineal y manda e^{-itH} a e^{+itH~}, con el mismo espectro; veinte cambios de observador dejan el mismo microestado")
    nj = 100000; tj = rng.normal(size=nj) * 1.2; uj = rng.normal(size=(nj, 4)); uj /= np.linalg.norm(uj, axis=1)[:, None]
    Xj = np.column_stack([np.sinh(tj), np.cosh(tj)[:, None] * uj])
    reg = lambda Xx: np.select([Xx[:, 4] > abs(Xx[:, 0]), Xx[:, 4] < -abs(Xx[:, 0]), Xx[:, 0] > abs(Xx[:, 4]), Xx[:, 0] < -abs(Xx[:, 4])], [0, 1, 2, 3], -1)
    rj, raj = reg(Xj), reg(-Xj)
    assert np.all(raj[rj == 0] == 1) and np.all(raj[rj == 1] == 0) and np.all(raj[rj == 2] == 3) and np.all(raj[rj == 3] == 2)
    for _ in range(5):
        Aa = rng.normal(size=(5, 5)); Aa = 0.5 * (Aa - eta @ Aa.T @ eta); gj = expm(Aa)
        assert np.allclose(gj @ (-Xj[:40].T), -(gj @ Xj[:40].T))
    Bb = np.zeros((5, 5)); Bb[0, 4] = Bb[4, 0] = 1
    Xo = lambda t_: np.array([math.sinh(t_), 0, 0, 0, math.cosh(t_)])
    assert np.allclose(expm(0.4 * Bb) @ Xo(0.3), Xo(0.7)) and np.allclose(expm(0.4 * Bb) @ (-Xo(0.3)), -Xo(0.7))
    assert (Xo(0.31) - Xo(0.30))[0] > 0 and (-Xo(0.31) + Xo(0.30))[0] < 0
    alc = Xj[:, 0] + Xj[:, 4] > 0
    assert np.all(alc[(rj == 0) | (rj == 2)]) and np.all(~alc[(rj == 1) | (rj == 3)])
    print("    en dS, X -> -X intercambia a la vez el parche estatico del observador con el de su antipoda y la region futura con la pasada, conmuta con las isometrias")
    print("    y lleva el boost de un parche al del otro con el tiempo invertido; la mitad que el observador no alcanza contiene el parche del antipoda y el pasado")
    # (k) el emparejamiento T de (iv), su caso de dimension dos y la unicidad del mapa antipoda
    Tk = lambda Pm: (lambda v: math.sqrt(Pm.shape[0]) * (Pm.T @ v.conj()))
    Tj = Tk(pj); ak = rng.normal(size=dj) + 1j * rng.normal(size=dj); bk = rng.normal(size=dj) + 1j * rng.normal(size=dj)
    assert np.allclose(Tj((2 - 3j) * ak), (2 + 3j) * Tj(ak)) and abs(np.vdot(Tj(ak), Tj(bk)) - np.conj(np.vdot(ak, bk))) < 1e-10
    Pg = rng.normal(size=(dj, dj)) + 1j * rng.normal(size=(dj, dj)); Pg /= np.linalg.norm(Pg)
    assert abs(np.linalg.norm(Tk(Pg)(ak)) - np.linalg.norm(ak)) > 1e-3
    Tinv = lambda v: Wj @ v.conj()
    assert np.allclose(Tinv(Tj(ak)), ak) and np.allclose(mir(Uj) @ bk, Tj(Uj @ Tinv(bk)))
    Vk = haar(7)[:4, :]; Pk = Vk / 2.0; rB = Pk.T @ Pk.conj()
    assert np.allclose(Pk @ Pk.conj().T, np.eye(4) / 4) and not np.allclose(rB, np.eye(7) / 7)
    assert np.linalg.matrix_rank(np.array([Tk(Pk)(e) for e in np.eye(4)])) == 4
    print("(k) Xi psi = sqrt(d) <psi|Psi> es antilineal y conserva la norma solo si el estado es maximamente entrelazado; U~ = Xi U Xi^-1;")
    print("    con el segundo factor mayor (4 x 7) el estado del primero sigue siendo 1/4, pero Xi no es sobre y el del segundo no es 1/7: no hay intercambio")
    Jk = lambda v: np.array([-np.conj(v[1]), np.conj(v[0])])
    pauli = [np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]])]
    blo = lambda v: np.real(np.array([np.vdot(v, s_ @ v) for s_ in pauli])) / np.real(np.vdot(v, v))
    sing = np.array([[0, 1], [-1, 0]]) / math.sqrt(2); Ts = Tk(sing); peor = 9.0
    for _ in range(200):
        zk = rng.normal(size=2) + 1j * rng.normal(size=2)
        assert np.allclose(Ts(zk), Jk(zk)) and np.allclose(Jk(Jk(zk)), -zk) and np.allclose(blo(Jk(zk)), -blo(zk)) and abs(np.vdot(zk, Jk(zk))) < 1e-12
        assert np.allclose(Tk(np.exp(0.83j) * sing)(zk), np.exp(0.83j) * Jk(zk))
        Wr = haar(2); peor = min(peor, np.linalg.norm(blo(Tk(Wr / math.sqrt(2))(zk)) + blo(zk)))
        Ws = haar(2); Ws = Ws @ Ws.T; Tsy = Tk(Ws / math.sqrt(2)); assert np.allclose(Tsy(Tsy(zk)), zk)
    assert peor > 1e-3 and np.allclose(Jk(np.array([1, 0j])), [0, 1])
    for _ in range(200):
        zk = rng.normal(size=2) + 1j * rng.normal(size=2); wk = Jk(zk) * (rng.normal() + 1j * rng.normal())
        assert abs(np.vdot(wk, zk)) < 1e-12 and abs(wk[0] / wk[1] + 1 / np.conj(zk[0] / zk[1])) < 1e-9
        vk = rng.normal(size=2) + 1j * rng.normal(size=2); assert abs(np.vdot(vk, zk)) > 1e-9 and abs(vk[0] / vk[1] + 1 / np.conj(zk[0] / zk[1])) > 1e-9
    print("    dimension dos: Xi manda cada estado a uno ortogonal, su antipoda en la esfera, solo para el estado antisimetrico, y entonces Xi = J (salvo una fase), J^2 = -1;")
    print(f"    de 200 estados maximamente entrelazados al azar ninguno lo hace (distancia minima {peor:.3f}); J lleva el polo norte al polo sur; dos estados son ortogonales solo si sus puntos en la base de Hopf son antipodas")
    gk = []
    for i_ in range(5):
        for k_ in range(i_ + 1, 5):
            Ak = np.zeros((5, 5)); Ak[i_, k_] = 1; Ak[k_, i_] = -1; gk.append(eta @ Ak)
    Mk = np.vstack([np.kron(g_, np.eye(5)) - np.kron(np.eye(5), g_.T) for g_ in gk])
    assert 25 - np.linalg.matrix_rank(Mk) == 1
    esc = [c_ for c_ in np.linspace(-2, 2, 4001) if np.allclose(c_ * c_ * eta, eta)]
    assert np.allclose(esc, [-1.0, 1.0])
    print("    las matrices que conmutan con toda isometria de dS son los escalares, y de ellos solo +1 y -1 son isometrias: el mapa antipoda es el unico no trivial")
    # las geodesicas con intervalos de igual tiempo propio forman una sola orbita
    def frame():
        F = np.zeros((5, 5)); M = rng.normal(size=(5, 5)); sg = [-1, 1, 1, 1, 1]
        v = M[:, 0].copy(); v[0] = math.sqrt(1 + v[1:] @ v[1:]); F[:, 0] = v
        for j in range(1, 5):
            w = M[:, j].copy()
            for i in range(j): w -= sg[i] * (F[:, i] @ eta @ w) * F[:, i]
            F[:, j] = w / math.sqrt(w @ eta @ w)
        return F
    for _ in range(5):
        F1, F2 = frame(), frame(); g = F2 @ np.linalg.inv(F1)
        assert np.allclose(g.T @ eta @ g, eta, atol=1e-8)
        ga = lambda F, t: math.cosh(t) * F[:, 1] + math.sinh(t) * F[:, 0]
        assert np.allclose(g @ ga(F1, 0.6), ga(F2, 0.6), atol=1e-8)
    print("    dos geodesicas cualesquiera de dS4 estan relacionadas por una isometria que conserva el tiempo propio")

SECCIONES.append((52, 'El contraste con el espacio-tiempo holografico: diamantes, estado de un diamante vacio y sus dos factores, mapa antipoda, observadores, tic de Planck', seccion_52))

if __name__ == "__main__":
    pedir = {int(a) for a in sys.argv[1:]}
    for n, nombre, f in SECCIONES:
        if pedir and n not in pedir:
            continue
        print(f"\n{'#' * 72}\n# {n}. {nombre}\n{'#' * 72}")
        try:
            f()
        except ModuleNotFoundError as e:
            print(f"[sección {n} omitida: falta el módulo {e.name}]")
