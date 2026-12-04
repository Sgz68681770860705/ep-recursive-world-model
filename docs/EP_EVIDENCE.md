# EP-OPEN-04 — Computational Evidence, Partial Derivations and Negative Results

**V0.1 · 2026-12-04 · Initial evidence inventory, not a complete historical audit**

[中文](EP_EVIDENCE.zh-CN.md) | [Conjecture](EP_CONJECTURE.md) | [Mathematics](EP_MATHEMATICS.md)
[Open research problems](EP_OPEN_PROBLEMS.md)

## Evidence policy

EP remains a conjectural research program. A mathematical identity derived under assumptions, an archived simulation, a fresh local rerun, and an independent physical measurement are different evidence classes. PASS in a historical report refers only to its stated model and gate. A failed gate is retained. This release contains selected historical reports, selected metrics and two local reruns, not the complete raw data of all earlier investigations. No external replication or empirical confirmation is claimed.

## 1. Evidence register

| Research | Evidence reviewed for this release | Status and limits |
|---|---|---|
| OPEN-03 dynamic link | Public source rerun; Git blob matched | Numerical illustration reproduced; binding and coupling are prescribed; no emergent hierarchy |
| U02/A00-01 energy ledger | Archived source rerun; archived JSON matched | Classical contact energy audit reproduced; no stable matter or physical S−1 |
| COLLISION-02B-DYN | Archived CSV and source inspected; selected metrics extracted | Reduced-order models have velocity-dependent failures; full sweep not rerun |
| U01 visibility | Archived CSV and source inspected | Port sensitivity depends on graph and observation; not a native causal geometry |
| M0.1 D3F2G | Historical report read | Restricted transverse response regression reported as formal PASS; raw trajectories not rerun |
| M0.1 D3H | Historical report read | Low-frequency closure BLOCKED; zero drag and finite inertia unproved |
| MAIN-01A | Analytical audit read | No nontrivial recurrent isolated self-binding in the stated repulsive model; dressed inertia BLOCKED |
| HOMOLOGY-01A-03 | Archived summary and source inspected | Exploratory two-body learned force comparison; test set was consulted in iteration, not a blind validation; no multibody test |
| GRAV-MOTION-02 | Original effective-model report read | Conditional static Green function; balanced internal source has no shared monopole; physical gravity OPEN |

## 2. Local reruns

The public OPEN-03 script was copied from GitHub, and the Git blob hash was checked against the retrieved source. The numerical output matched the published JSON. The archived U02 energy audit was executed in a separate local directory without changing its equations, and the resulting summary matched the mounted historical summary. Environment: NumPy 2.3.5, SciPy 1.17.0. All quantities below are in model units. This is a local reproducibility check, not independent third-party replication.

| Test | Result |
|---|---:|
| OPEN-03 v=0.25 maximum link change | 0.03345062088 |
| OPEN-03 v=1 maximum link change | 0.51874443478 |
| U02 initial energy | 0.5 |
| U02 final energy | 0.4999999999615612 |
| U02 final internal energy | 0.00246454120305 |
| U02 maximum absolute energy drift | 3.84388632035e-11 |
| U02 maximum absolute total momentum drift | 6.66133814775e-16 |

[OPEN-03 code](../experiments/EP-OPEN-03/recursive_response_demo.py), [published results](../experiments/EP-OPEN-03/results.json), [U02 code](../experiments/EP-OPEN-04/U02/ep_gr_01a_00_a00_01_u02_energy_audit.py), [audit metrics and selected excerpts](../evidence/EP-OPEN-04/audit_metrics.json).

Run from repository root:

```bash
python -m pip install numpy==2.3.5 scipy==1.17.0 pandas
python experiments/EP-OPEN-03/recursive_response_demo.py
python experiments/EP-OPEN-04/U02/ep_gr_01a_00_a00_01_u02_energy_audit.py
```

The second script writes a CSV and summary JSON next to itself. The full regenerated CSV is not committed here. Floating-point differences across platforms are possible. The finite U02 reference is separated unexcited units, not an actual S−1 background. Total momentum is nonzero; the energy excess is scattering energy, not a stable object's rest energy.

## 3. Spectral reduction and relation visibility (archived excerpts)

The collision study compares modal truncations of two classical oscillator chains. Select budget-four models using worst score at training speeds 0.3 and 0.9; then read the archived score at 0.2, 0.6, 1.2. Score is the maximum of relative force-trace, peak-force, contact-duration and internal-energy errors. A linear-contact single-residual-oscillator model (retained modes 234) gives about 6.77% maximum error. For nonlinear contact power 1.5, the single model (123) gives 81.21% at 1.2, versus 21.66% for hybrid (234). The hybrid is not uniformly superior or universally accurate. Spectral moments are conditional reductions, not proof of a unique microscopic kernel.

In U01, a four-node oscillator graph with a selected observation port can hide modes. At the finest archived step 0.0025, the center port has Krylov rank 2 and max difference of the compared q trajectories 1.11e-15; a leaf port has rank 3 and difference 0.796365. Unequal edge weights can raise rank to 4. These comparisons support model-dependent observability, not a universal physical relation law. External switching is not autonomous link dynamics and can inject work.

In HOMOLOGY-01A-03, for alpha=0.5 the archived normalized all-state force RMSE changes from 0.30396 (M0) to 0.04288 (M1 learned); alpha=0 gives 0.03749 and 0.03937. The test set was consulted during iterative feature/model development, so these are exploratory estimates, not an untouched holdout. Oracle force reproduction is not an independent prediction; no native higher-order generator was established. Full source/data packages for these three investigations are not yet part of this release.

## 4. Background response, binding and inertia

[D3F2G original report](../evidence/EP-OPEN-04/archive/REPORT_20260902-113558_D3F2G.md) reports fresh paired-kick comparison for modes n=1,3 over t≤1.2, normalized RMS 0.130828 and cosine 0.991407 without fitted scale. This supports a restricted collective response in the selected model. [D3H report](../evidence/EP-OPEN-04/archive/REPORT_20260902-114907_D3H.md) shows that background response alone does not identify object-source/reaction couplings. At T=30, the candidate K1 varies from 0.159904 to 0.467183 for N=96 to 384. Order of thermodynamic and zero-frequency limits remains unresolved.

[MAIN-01A analytical audit](../evidence/EP-OPEN-04/archive/EP_MAIN_01A_STABLE_CARRIER_AND_DRESSED_INERTIA_AUDIT.md) proves, for smooth free-space repulsive central pair forces, a convex relative size moment: I''=4T_rel+2 sum r_ij F_ij≥0. A trajectory bounded for all positive and negative time must have constant I. This excludes nontrivial recurrent isolated binding under those assumptions, not medium-supported excitations or every finite-lived metastable event. The exact global Galilean boost mass Nm is an input-mass sum, not emergent inertia. The conditional correction M_mode+b^T K^(-1)b assumes a stable carrier and controlled reduced Lagrangian; it is not a measured mass of M0.1.

## 5. Conditional long-range response and negative gravity controls

[GRAV-MOTION-02 report](../evidence/EP-OPEN-04/archive/EP-GRAV-MOTION-02.md) uses three prescribed scalar displacement fields, with stiffnesses (1,1/2,1/4), inertias (1,1/4,1/16) and nearest-layer coupling 2. Its shared zero mode gives a conditional 1/r response for a prescribed monopole. The static Green function for the first component is (4/7 + (2/5) exp(-2r) + (1/35) exp(-sqrt(14)r))/(4 pi r).

For a co-located balanced source (1,-1,0), the shared-mode projection vanishes; only the screened terms remain in this model. A generic spatially separated zero-net source may have multipoles. Neither case proves a universal gravitational mass. The report also finds a possible finite-k radiation channel below the long-wave speed; phase matching is not a measured drag force. A separate pure conformal metric coupling gives zero leading light bending, not GR. These are restrictions on specified models, not a no-go theorem for all EP candidates.

## 6. Pending archive and participation

Full historical datasets, code, parameter freezes, original failure logs, source hashes and independent replication still need systematic archival. The four linked Markdown reports are retrieved text copies, not certified byte-identical archives; historical statuses are preserved, not newly certified. No historical raw trajectories for D3F2G/D3H or full GRAV FFT sweep were rerun. The evidence inventory does not upgrade the physical status of EP. We welcome replication, counterexamples and independent tests, especially of source/reaction coupling, stable carrier identity, low-frequency limits and scale closure. AI assisted this compilation. Existing repository licensing remains unchanged.
