# Recursive Convolution and Hierarchical Dynamics: Mathematical Foundations of EP

**EP-OPEN-03 · v0.1 · 2026-12-04**  
[简体中文](EP_MATHEMATICS.zh-CN.md) | [Core conjecture](EP_CONJECTURE.md) | [Philosophical foundations](EP_PHILOSOPHY.md)
[Evidence and negative results](EP_EVIDENCE.md)

**Status: candidate mathematical framework, conditional derivations and classical numerical illustration; not a validated fundamental EP law.**

## 1. Objects and relational identity

Let \(\Omega_n\) denote a level's state space, \(Z_n\) its states, L relations, \(U_t\) evolution (or iterations of U for discrete events), \(C_n:\Omega_n\to\Omega_{n+1}\) coarse-graining, and \(O_n\) observation. Relations should correspond to operational exchange channels or response dependencies; correlation alone is insufficient. L can be a function of Z or an independent dynamical variable. Independent variables require their own degrees of freedom, energy and conservation ledger.

$$
\dot Z=F(Z,L,u),\qquad \dot L=G(Z,L,u),\qquad Y=O(Z,L).
$$

u is a controllable external input; in a closed system it must be removed or its physical source included. The fundamental rule is unspecified. Continuous time, coordinates and graph structure in illustrative models are inputs, not emergent results.

## 2. Precise meaning of recursive convolution

Fixed convolution requires suitable linear time-invariant conditions. More generally use a causal response functional. With W=(Z,L), linearize along a reference history:

$$
\delta\dot W=A(t)\delta W+B(t)\delta u,\qquad
\delta Y=D(t)\delta W+E(t)\delta u.
$$

Let \(\partial_t\Phi(t,s)=A(t)\Phi(t,s)\), \(\Phi(s,s)=I\). Variation of constants gives

$$
\delta Y(t)=D(t)\Phi(t,t_0)\delta W(t_0)
+E(t)\delta u(t)+\int_{t_0}^t D(t)\Phi(t,s)B(s)\delta u(s)ds.
$$

The two-time kernel \(K(t,s)=D(t)\Phi(t,s)B(s)\) is defined for s≤t and zero for s>t. Changing the reference history may change K. Initial-state and direct-response terms cannot be omitted. Only under appropriate stationary linear time-invariant conditions does the kernel reduce to K(t−s). Strong nonlinearity requires full functionals or higher-order response. “Recursive convolution” is a research label for coevolution of organization and response, not a claim that every process is an ordinary convolution.

## 3. Hierarchical elimination, feedback and memory

For the finite linear system

$$
\dot x=A x+B y,\qquad \dot y=C x+D y,
$$

elimination of hidden y gives

$$
\dot x(t)=Ax(t)+Be^{D(t-t_0)}y(t_0)
+\int_{t_0}^t Be^{D(t-s)}Cx(s)ds.
$$

The memory kernel is \(Be^{D\tau}C\), not an independently inserted friction term. Initial-state information remains; finite reversible systems may recur. Feedback-coupled levels require joint solution, not just multiplication of feed-forward kernels.

For stationary linear frequency-domain operators \(D_0,D_1,D_2\) with adjacent off-diagonal couplings \(C_{ij}\), the Schur complement is

$$
D^{eff}_0=D_0-C_{01}(D_1-C_{12}D_2^{-1}C_{21})^{-1}C_{10}.
$$

This assumes the relevant inverses and causal boundary conditions. Zero modes and poles require explicit constraints, regularization and order of limits. This standard identity is not unique to EP. Low-frequency inertia, static spatial response and propagation spectra may be compared, but gravity does not follow from matrix form alone.

## 4. Minimal conservative dynamic-relation example

Take two unit-mass one-dimensional coordinates x1,x2 and an internal link coordinate a of unit inertia with conjugate momentum pa. All quantities are in dimensionless model units. The positive stiffness law is chosen by construction, not derived from EP collisions.

$$
H=\frac{p_1^2+p_2^2+p_a^2+a^2}{2}
+\frac12 k(a)r^2,\qquad r=x_2-x_1,\quad k(a)=2+\tanh a.
$$

$$
\ddot r=-2k(a)r,\qquad
\ddot a+a=-\frac12\operatorname{sech}^2(a)r^2.
$$

$$
a(t)=a(0)\cos t+p_a(0)\sin t
-\frac12\int_0^t\sin(t-s)\operatorname{sech}^2(a(s))r(s)^2\,ds.
$$

Since H is autonomous and translation invariant, H and P=p1+p2 are conserved in exact dynamics. Stiffness is between 1 and 3; H is nonnegative and finite energy bounds relative and internal coordinates, while the center of mass is free. The integral identity follows by solving the forced unit-frequency oscillator and is an implicit nonlinear history relation. Motion changes a, a changes k, and k changes motion. This illustrates response changing future response within one conservative system, not new topological edges, multiple recursive levels or permanent memory.

## 5. Numerical illustration and control

Initialize x1=x2=a=pa=0, p1=−v,p2=v. The dynamic case evolves under the full Hamiltonian; the frozen case constrains a=pa=0 and is a different constrained model, not another free trajectory of the same system. The frozen relative solution is r=v sin(2t). Both have initial energy v².

DOP853, rtol=1e−11, atol=1e−13, t in [0,8], 1601 output points, maximum steps 0.02 and 0.01. The table reports measured results (fine step; step difference is the maximum state-component discrepancy between dynamic runs). No parameters were fitted; no preregistered statistical pass threshold was set. This is exploratory illustration only.

| v | max abs(a) | max abs(k−2) | max abs(r−r_frozen) | max abs(H−H0) | max abs(P−P0) | max step difference |
|---:|---:|---:|---:|---:|---:|---:|
| 0.25 | 0.0334506 | 0.0334382 | 0.0127180 | 1.11e-16 | 0 | 2.78e-16 |
| 1.0 | 0.518744 | 0.476730 | 0.796134 | 2.89e-15 | 0 | 2.32e-15 |

[Python source](../experiments/EP-OPEN-03/recursive_response_demo.py) | [Measured JSON](../experiments/EP-OPEN-03/results.json)

Run:
```bash
pip install numpy scipy
python experiments/EP-OPEN-03/recursive_response_demo.py
```

The small drifts reflect this smooth finite example's numerical accuracy, not a general error bound. Independent reproduction, time-reversal audit and blind cross-parameter tests were not performed. The frozen control conserves energy and exhibits no link change. This does not establish the independent identity of real physical relations. Binding is prescribed in the model, so autonomous matter formation cannot be claimed.

## 6. Conservation, closure and observability

For a closed autonomous Hamiltonian, energy conservation follows from time-translation symmetry; physical momentum conservation requires spatial translation symmetry and a defined generator. Graph exchange bookkeeping \(\Delta p=Bj\) with zero column sums of incidence B conserves the summed exchange quantity, but does not establish that p is mechanical momentum or that j is uniquely identified.

Exact deterministic memoryless coarse closure on a specified domain and time interval requires

$$
C(U_t z)=\bar U_t(C(z)).
$$

A necessary and sufficient condition for a well-defined projected map on the image is that equal initial projections imply equal future projections. If it fails, augment state or history and test independently; a prediction residual is not automatically new physics.

Do not double-count the same degrees of freedom in H or P at different scales. Nested hierarchies require scale maps and convergence diagnostics. If degrees of freedom are distinct, assign interaction energies consistently. Use independent interventions, response measurements and identifiability tests rather than edge counts or homology alone.

## 7. Physical interfaces and future tests

Candidate mass interfaces under explicit assumptions are

$$
M_E=\frac{\Delta H_{rest}}{c_*^2},\quad
(M_i)_{ab}=\left.\frac{\partial P_a}{\partial V_b}\right|_{V=0}.
$$

Calibrate c_* independently; identify a stable localized structure and background subtraction first. Passive mass comes from external-field response and active mass from far-field source strength; neither is defined by the energy ledger alone.

For stationary velocity response, if \(P(t)=M_0V(t)+\int_0^\infty K_M(s)V(t-s)ds\) with a convergent integral, zero-frequency mass is \(M_0+\int K_M\). This does not guarantee zero steady drag: force response, total momentum, long-time limits and background recurrence require independent tests.

Freeze models and observables before testing cross-level closure, independent kernel predictions, stability and scale convergence, compatibility of long-range static response with low-frequency inertia, and established relativistic and gravitational constraints. Physical predictions must be independent of fitting and calibration samples.

## 8. Related work and contributions

Mori's projection and memory methods and adaptive networks already provide related mathematics. EP's potential contribution is to derive and validate recursive relations and unified physical responses across scales from a common physical dynamics, not to claim novelty for memory, feedback or Schur complements themselves. AI-inspired dynamic weights, message passing and state-space models are computational tools, not physical validation.

The following are starting references, not a comprehensive literature review.

- H. Mori (1965), Transport, Collective Motion, and Brownian Motion, [doi:10.1143/PTP.33.423](https://doi.org/10.1143/PTP.33.423).
- T. Gross and B. Blasius (2008), Adaptive coevolutionary networks: a review, [doi:10.1098/rsif.2007.1229](https://doi.org/10.1098/rsif.2007.1229).

Independent reproduction, counterexamples, smaller models and falsifiable predictions are welcome. This document and illustrative code were prepared with AI assistance and are not peer reviewed. Existing repository licensing and historical files remain unchanged.
