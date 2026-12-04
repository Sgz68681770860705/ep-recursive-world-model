# EP-MAIN-01A — Stable Carrier Admissibility & Dressed-Inertia Prerequisite Audit

**Date:** 2026-11-08  
**Model:** bare M0.1, frozen.  
**Method:** analytical derivation and previously frozen historical evidence only. No new microscopic trajectories, Hamiltonian terms, parameter adjustments, or unfrozen post hoc thresholds.

## Executive verdict

- **MAIN-01A analytical necessary-condition audit: PASS.** The admissibility test is completed, not the object-formation objective.
- **Isolated self-bound S1 in bare M0.1: FAIL (native pair sector; proven no native binding mechanism).** This repeats and strengthens the archived EP-PS0 conclusion with an explicit free-space virial identity.
- **D3M: collective reconstructive local precursor, historical FORMAL PASS; mature S0: OPEN.** Never promote a localized field pattern to a bound particle.
- **D3T: persistent translation gate FAIL; D3U: nonzero linear momentum-to-collective-translation susceptibility NOT IDENTIFIED / formal tested-gate FAIL.** Translation/inertia gate not activated.
- **Effective dressed inertial mass of a localized moving carrier: BLOCKED.** The conditional effective-Lagrangian mathematics remains available but no physical carrier has been admitted.
- **EP-LOR: NOT ESTABLISHED.** This is especially important since bare M0.1 is microscopically Galilean.

## 1. Model and scope

The frozen Hamiltonian is

\[
H_N=\sum_i\left(\frac{|p_i|^2}{2m}+\frac{I_i^2}{2\mathcal J}\right)+\sum_{i<j}\left(U_0+\lambda\sin^2(\theta_i-\theta_j)\right)\psi(r_{ij}/\epsilon),
\]

with \(U_0=10,\lambda=4,m=\mathcal J=\epsilon=1\), and \(\psi(s)=e^{-1/(1-s^2)}\) for \(0\le s<1\), zero otherwise. Distinguish a finite isolated cluster in unconfined space from a medium-supported collective mode in a periodic finite-density box. A positive finite-density pressure or sound pole does not establish vacuum self-binding.

## 2. Isolated finite-cluster no-binding argument

For fixed internal angles, every radial contact force obeys

\[
F_{ij}^{(r)}=-\partial_{r_{ij}}U_{ij}\ge0,
\]

because the phase-dependent prefactor is positive and \(\psi'(r)\le0\). Uniform spatial dilation does not increase pair energy and eventually removes all contacts, so there is no isolated finite-radius binding minimum arising from the native pair sector (EP-PS0).

We can also use an exact virial identity for **free-space**, without periodic-boundary artifacts. Define

\[
X_{\rm CM}=N^{-1}\sum_i x_i,\quad
\mathcal I=\sum_i m|x_i-X_{\rm CM}|^2,
\]

and the relative translational kinetic energy

\[
T_{\rm rel}=\sum_i\frac{|p_i-P/N|^2}{2m}.
\]

Hamilton's equations imply

\[
\boxed{\ddot{\mathcal I}=4T_{\rm rel}+2\sum_{i<j}r_{ij}F_{ij}^{(r)}\ge0.}
\]

If an isolated trajectory is spatially bounded for all positive and negative time, \(\mathcal I(t)\) is a bounded convex function on \(\mathbb R\) and therefore constant. It follows that \(T_{\rm rel}=0\) and the radial virial vanishes identically. In that exceptional limit, constituents are stationary and noninteracting (or degenerate); there is no finite restoring binding curvature. A nontrivial bound, recurrent isolated cluster is excluded for this repulsive free-space pair model. This result does **not** rule out localized quasiparticles/defects in an *ambient material medium*, where the far-field boundary condition and medium energy are essential.

## 3. Exact Galilean global boost is not emergent inertial dressing

Let the original trajectory be \(Z(t)=\{x_i(t),p_i(t),\theta_i(t),I_i(t)\}\). Then

\[
x'_i(t)=x_i(t)+Vt,\quad p'_i(t)=p_i(t)+mV,\quad\theta'_i=\theta_i,\quad I'_i=I_i
\]

is another exact trajectory (positions understood modulo box length for periodic simulations). Hence

\[
P'=P+NmV,\qquad H'=H+V\cdot P+\tfrac12 Nm|V|^2.
\]

For \(P=0\),

\[
\boxed{E_{\rm whole}(P)=E_{\rm whole}(0)+\frac{|P|^2}{2Nm},\qquad \frac{dP}{dV}=Nm.}
\]

This is the **bare full-system center-of-mass mass**. It neither tests localized carrier motion relative to a background nor generates a Lorentzian mass shell. M0.1 already contains a mass \(m\); any valid statement of emergent inertia must refer to the *effective mass of a genuinely identified collective excitation relative to the medium*, not the origin of all bare inertia.

## 4. Historical carrier gate, based on frozen records

| Evidence | Historical result | Permitted interpretation |
|---|---|---|
| PH1R | PASS | Global positional/contact order, not local S0 |
| D3M | FORMAL PASS; 36 long patches; \(\tau\approx5.8929\); 34/36 core-turnover; 59.60% pooled heldout prediction improvement | Hydro-orthogonal reconstructive **precursor**; not a stable material object |
| D3L | Phase-specificity 1.078453 versus frozen >1.10 | FAIL on that specific gate; do not silently overwrite D3M's distinct PASS |
| D3N | Front entry 0.566596, rear exit 0.560669, both below 0.60 | Directional reconstructive translation FAIL |
| D3T | Only 2 e1 and 1 e2 persistent translating branches; support admission 7/12 versus >=9 | Tested finite impulse does not demonstrate persistent collective translation |
| D3U | Collective odd-response and linearity fail; 95% \(\chi\) intervals include zero | Momentum-to-collective translation susceptibility NOT IDENTIFIED |
| D3V | NOT ACTIVATED | Translation-tangent/zero-mode and conjugate-generator question still open |
| FP-14 P0 | PARTIAL source audit and partial numerical reconstruction | Do not promote the mature S0 identity or unseal confirmation group prematurely |

Relevant frozen records: `EP_PS0_report.md`, `REPORT(20260903-025648).md` (D3M), `REPORT(20260903-025039).md` (D3L), `REPORT(20260903-031245).md` (D3N), `REPORT(20260903-050749).md` (D3T), `REPORT(20260903-051721).md` (D3U), `EP-REC-F14-00-PREREG-01-v1.0.md` (FP-14 gates).

## 5. Conditional effective-inertia formalism: **not yet a measured result**

Only after an independently persistent localized field carrier is identified may one define its collective coordinate \(X\), show a slow dynamical translation tangent \(-\partial_xq_0\), identify its conjugate momentum \(P_X\) from microscopic symplectic reduction, and construct physically distinct moving branches \(Z_V\) relative to the background. A *formal* spatial shift of a transient field is not proof of a neutral dynamical zero mode. An applied particle impulse is not automatically a generalized force conjugate to the collective coordinate.

Under a separate controlled low-velocity effective-Lagrangian assumption,

\[
L=\frac12M_{\rm mode}V^2+Vb^T\eta+\frac12\dot\eta^TC\dot\eta-\frac12\eta^TK\eta,
\]

adiabatic elimination with positive-definite \(K\) yields \(\eta=K^{-1}bV\), hence

\[
M_{\rm eff}(0)=M_{\rm mode}+b^TK^{-1}b.
\]

This is a **conditional model identity**; it is not automatically valid for the actual M0.1 field patch and cannot be used to bypass the missing collective coordinate. Frequency dependence \(M_{\rm eff}(\omega)\) additionally requires a causal and stable response kernel, treatment of damping and continuum modes, and explicit order-of-limits checks.

Where a legitimate moving family exists, define excitation energy and momentum after specifying the *same comparison background and conserved charges*, and test

\[
M_{\rm physical}=\left.\frac{dP_X}{dV}\right|_{V=0},\qquad
\frac{dE_{\rm exc}}{dP_X}=V
\]

only when the respective reduced variational structure and branch actually exist. Subtract exact overall COM boost and finite-volume counterflow; do not identify \(P_X\) with \(P_{\rm whole}\) by fiat.

## 6. Two admissible routes and the decision gate

**Route M (no model change):** Treat bare M0.1 as a finite-density background model. Search for a *medium-supported* localized excitation/defect with reproducible field identity, controlled relative velocity and a neutral/sluggish translational tangent, not a vacuum self-bound S1. Historical D3M is the nearest precursor but D3T/D3U are negative. With existing data/identification gates still OPEN, the dressed inertia measurement is BLOCKED. This route is allowed to explore operational condensed-matter-like emergent inertia without claiming the ultimate formation of isolated matter.

**Route H (hierarchical physical-particle program):** To obtain a truly isolated S1 particle, the missing \(S_{-1}\to S_0\) inward/restoring response must have an independent microscopic parent and a separately frozen model identity. An *ad hoc* attractive interaction, imposed radius, or unparented kernel is inadmissible. The first separate gate is EP-PS1: derive the sign, nonlocal scale/frequency dependence, conservation ledger, and robustness of the lower-layer binding response **before** changing any M0.1 calculation. A simple post hoc term \(-B/R^q\) can illustrate scale competition but is not a derived EP mechanism.

The two routes must not be conflated. A medium-supported mode may be long lived without being self-bound after the medium is removed, and a response kernel may look attractive after coarse-graining but cannot be asserted to create a genuinely isolated bound state contrary to the exact full-model energy/virial ledger.

## 7. Gates and recommended next step

1. **MAIN-01A (this audit):** analytical carrier-admissibility classification — PASS; self-bound target FAIL for bare M0.1.
2. **MAIN-01B:** binding-response parentage and carrier-route gate — **ANALYTICAL NEXT**. Formulate a microscopic response candidate or rigorously delimit what bare M0.1 medium quasiparticles can establish. No new micro Hamiltonian or simulations authorized.
3. **MAIN-01C:** stable carrier qualification (identity, localization, finite lifetime versus relevant time scales, robustness and spectrum) — BLOCKED pending a viable candidate and frozen verification.
4. **MAIN-01D:** translation tangent / conjugate momentum — BLOCKED pending MAIN-01C; preserve D3V not-activated status.
5. **MAIN-01E:** dressed inertia and memory — BLOCKED pending translation gate.
6. **MOTION / LOR-1 / LOR-2 / PROBE / MINK:** downstream, no inferred PASS.

**Research-management decision:** freeze A6 RAW-G as DATA UNAVAILABLE and do not repeatedly search the same archives. No resimulation. Maintain separate published analytical identities, historical model tests, and unresolved hypotheses.

**Final:** \(\boxed{\mathrm{MAIN\!-01A=ANALYTICAL\ PASS};\quad \mathrm{stable\ self\!-bound\ S1\ in\ bare\ M0.1=FAIL};\quad \mathrm{dressed\ inertia=BLOCKED}.}\)