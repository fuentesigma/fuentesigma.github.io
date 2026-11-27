---
title: Quantum sensing with a driven oscillator that returns to the vacuum
year: 2026
description: A quadratic oscillator whose stiffness varies in time along a closed loop of the symplectic group passes through strong parametric gain and returns to the vacuum, enlarging its response to a weak force without squeezing the output.
summary: A weak force displaces a quantum oscillator, and squeezing the probe is the usual way to measure the displacement better. Here the stiffness of the oscillator is varied along a closed loop instead, and the probe passes through strong parametric gain and returns to the vacuum, ready for the next cycle with nothing to prepare.
image: figures/concept.png
image_alt: A flux pumped SQUID read by homodyne detection, with Wigner functions of a squeezed protocol and of an evolution loop
date: 2026-11-27
updated: 2026-11-27
doi: 10.1007/s44464-026-00048-2
---

A weak force displaces a quantum oscillator in phase space, and the quantum Fisher information sets how precisely that displacement can be measured. The usual way to raise it is to squeeze the probe, but squeezing is fragile, has to be remade at every cycle and fades as the oscillator loses energy. This entry describes a different route, in which the stiffness of the oscillator is varied in time along a closed loop of the symplectic group. The probe passes through strong parametric gain and returns to the vacuum with no squeezing left, carrying only the displacement produced by the signal. The gain enlarges the response to the signal instead of lowering the noise, and cycles follow one another with nothing to prepare in between. The work is published in Discover Quantum Science [1].

## Two routes to sensitivity {#routes}

A quantum sensor is an apparatus arranged in such a way that the displacement it accumulates under a weak signal is large and easy to read. Its precision rests on how the probe is prepared, how it evolves while the signal acts and how its final state is read. For a parameter $\varepsilon$ encoded in the state of the probe, the quantum Cramér–Rao bound limits the variance of any estimate to $\mathrm{Var}(\hat\varepsilon) \geq 1/(N\mathcal{F})$ after $N$ repetitions, where $\mathcal{F}$ is the quantum Fisher information [2].

Two traditions have dominated the design of the evolution. Caves showed that squeezing the initial state below the vacuum uncertainty in one quadrature improves the precision [3]. Ramsey's sequence and the pulse trains derived from it gain precision instead by placing short pulses before and after a period of free evolution [4]. A squeezed state, however, decays quickly under dissipation and must be prepared anew at the start of every cycle, and pulse sequences act only at isolated instants.

A third tradition begins with Mielnik's observation that the motion of a quantum particle can be steered and returned to its starting point by fields that vary in time [5]. When the propagator of a quadratic Hamiltonian returns to the identity after one period, the probe has traced an evolution loop [6]. Inside a loop the probe may visit the squeezing regime, amplifying the signal as it passes, but closure forces the squeezing to unwind before the cycle ends. The probe returns to the vacuum with a pure displacement, the noise stays at the level of the vacuum, and nothing needs to be prepared before the next cycle.

![Two routes to sensitivity on the same device. The strip along the top is the device. A pump enters the SQUID, whose external flux sets the elastic coefficient $\beta(t)$, the signal couples to the phase, and one quadrature of the output is measured by homodyne detection. In each row the first panel is the control over one cycle and the other three are Wigner functions at the start of the cycle, halfway through it and at the measurement. The dotted circle is the vacuum and the arrow is the displacement produced by the signal, drawn larger than it is. Panel a, a preparation stage makes 9 dB of squeezing, and the state still carries it at the end. Panel b, the designed loop squeezes the probe transiently, up to a rapidity $\rho_* = 1.31$, and returns it to the vacuum displaced 1.47 times more than the loop with constant $\beta$.](figures/concept.png){width="1030" height="920" alt="Circuit of a flux pumped SQUID read by homodyne detection, above two rows of control waveforms and Wigner functions comparing a squeezed state protocol with an evolution loop"}

## The oscillator {#model}

The device considered is a Josephson parametric amplifier, a SQUID shunted by a capacitance $C_{\rm s}$ and threaded by an external flux $\Phi_{\rm ext}$. Its conjugate variables are the superconducting phase $\varphi$ across the SQUID and the number $n$ of Cooper pairs, with $[\varphi,n]=\mathrm{i}$. A weak signal of strength $\varepsilon$ and profile $s(t)$ couples linearly to the phase, and in units with $\hbar = 1$ the Hamiltonian reads

$$ H = 4E_{\rm C}\,n^{2} - E_{\rm J}\cos\varphi + \varepsilon s\,\varphi, \qquad E_{\rm J} = E_{\rm J}^{\max}\cos\left(\pi\frac{\Phi_{\rm ext}}{\Phi_{0}}\right) , $$ {#eq:hamiltonian}

where $E_{\rm C}$ is the charging energy and $\Phi_0 = h/2e$ the flux quantum. When $E_{\rm J}/E_{\rm C} \gg 1$ the fluctuations of the phase are small, and the cosine may be expanded to second order. In dimensionless variables $\chi \propto \varphi$ and $\nu \propto n$, with $[\chi,\nu]=\mathrm{i}$ and time measured in units of the plasma frequency $\omega_0 = \sqrt{8E_{\rm C}E_{\rm J}^{\max}}$, the device becomes a parametric oscillator with a linear drive,

$$ \mathcal{H} = \tfrac12\left(\nu^{2} + \beta\chi^{2}\right) + \varepsilon\tilde s\,\chi, \qquad \beta = \cos\left(\pi\frac{\Phi_{\rm ext}}{\Phi_{0}}\right) . $$ {#eq:oscillator}

The elastic coefficient $\beta$ is the control. It is bounded by $\lvert\beta\rvert \leq 1$, and it may become negative, which inverts the Josephson potential for as long as the flux bias stays beyond half a flux quantum. The quadratic approximation survives the inversion. The constraint that matters is that the phase variance stays small along the loop, which caps the depth $\rho_*$ of the squeezing that the loop may use,

$$ \rho_{*} \ll \tfrac14\ln\left(\frac{E_{\rm J}^{\max}}{2E_{\rm C}}\right) . $$ {#eq:window}

## Evolution loops and the function θ {#theta}

Without the signal the Heisenberg equations of @eq:oscillator are linear, and the pair $\mathcal{Q} = (\chi,\nu)^{\intercal}$ evolves by a matrix $u(t,t_0)$ of the symplectic group $\mathrm{Sp}(2,\mathbb{R})$,

$$ \frac{\mathrm{d}u}{\mathrm{d}t} = \begin{pmatrix} 0 & 1 \\ -\beta(t) & 0 \end{pmatrix} u, \qquad u(t_0,t_0) = \mathbb{1} . $$ {#eq:propagator}

When $\beta = 1$ the evolution is a pure rotation of the phase plane, and when $\beta = -1$ a pure squeeze along the bisector of the axes. Every symplectic matrix factors as a rotation, a squeeze and a second rotation, $u = k(\varphi_1)\,a(\rho)\,k(\varphi_2)$, where $a(\rho) = \mathrm{diag}(e^{\rho},e^{-\rho})$. The rapidity $\rho \geq 0$ measures how far the propagator has strayed into the squeezing directions of the group, and a loop closes at the identity, where $\rho = 0$.

Loops are easier to design in the inverse direction, starting from the propagator and not from the field. When $\beta$ is even about the centre of the interval, the whole propagator is carried by one smooth function $\theta(t)$ and its derivative [7, 8, 9], and the field follows from $\theta$ algebraically,

$$ u = \begin{pmatrix} \dot\theta & \theta \\[0.3em] \dfrac{\dot\theta^{2}-1}{\theta} & \dot\theta \end{pmatrix}, \qquad \beta = -\frac{2\ddot\theta\,\theta - \dot\theta^{2} + 1}{\theta^{2}} . $$ {#eq:theta}

This is the parameterisation used in the entry on [learning in the trap field of a confined ion](../lion/), applied here to sensing. The loop closes when $\theta$ vanishes at both ends of the interval with unit slope, and $\beta$ stays finite at every interior zero of $\theta$ provided $\dot\theta = \pm1$ there. A loop is then designed by choosing $\theta$, reading off $\beta$ and translating it into the flux $\Phi_{\rm ext} = (\Phi_0/\pi)\arccos\beta$ to be applied at the bias line, with no numerical integration involved.

## The signal leaves a displacement {#response}

With the signal present, the propagator factors into the unperturbed evolution and an operator $W$ that carries the perturbation. The position at different times commutes to a number, the Baker–Campbell–Hausdorff series stops after one term, and the factor $W$ is a displacement in phase space [6],

$$ W(T) = e^{\mathrm{i}\xi}\exp\!\big(-\mathrm{i}\varepsilon\left[\alpha\chi_0 + \gamma\nu_0\right]\big), \qquad \alpha = \int_{t_0}^{T}\!\mathrm{d}t\;\tilde s\,u_{11}, \quad \gamma = \int_{t_0}^{T}\!\mathrm{d}t\;\tilde s\,u_{12} , $$ {#eq:displacement}

where $\xi$ is a phase. The response coefficients $\alpha$ and $\gamma$ are the projections of the signal onto the two entries of the first row of the propagator. In general the output is both squeezed by the unperturbed evolution and displaced by $W$. At the end of a loop, however, the unperturbed evolution is a global phase, and the output is the vacuum displaced by $\varepsilon(\gamma,-\alpha)$. For a vacuum probe the Fisher information is then [10]

$$ \mathcal{F}_{\rm vac} = 2\left(\alpha^{2} + \gamma^{2}\right) , $$ {#eq:qfi}

two integrals of the signal against the propagator. A squeezed vacuum aligned with the response multiplies @eq:qfi by $e^{2s}$, where $s$ is its squeezing parameter, and the improvement comes entirely from the preparation. In a loop it comes instead from the path. Wherever $\rho > 0$, the entries of $u$ grow like $\cosh\rho$ and $\sinh\rho$, the integrals in @eq:displacement accumulate that gain, and the return to $\rho = 0$ at the end of the cycle does not undo what they have gathered. The probe unsqueezes but the displacement survives.

## How much a loop can gain {#bounds}

The Cauchy–Schwarz inequality bounds each response integral by the energy $\lVert\tilde s\rVert^{2} = \int\tilde s^{2}\,\mathrm{d}t$ of the signal times the norm of a row of the propagator. In the factored form of $u$, the squared norm of the first row is $\cosh2\rho + \sinh2\rho\cos2\varphi_1$, which never exceeds $e^{2\rho}$. Treating $\alpha$ and $\gamma$ together as the image of one linear map sharpens the bound, and the three estimates form a chain,

$$ \mathcal{F}_{\rm vac} \;\leq\; 2\lVert\tilde s\rVert^{2}\,\lambda_{\max}(G) \;\leq\; 2\lVert\tilde s\rVert^{2}\!\int_{t_0}^{T}\!\mathrm{d}t\,\left(u_{11}^{2}+u_{12}^{2}\right) \;\leq\; 2\lVert\tilde s\rVert^{2}\!\int_{t_0}^{T}\!\mathrm{d}t\;e^{2\rho} , $$ {#eq:bounds}

where $G_{jk} = \int u_{1j}u_{1k}\,\mathrm{d}t$ is the Gram matrix of the first row of the propagator. The first bound is reached exactly by the signal matched to the loop, the top eigenfunction of $G$, and no waveform of the same energy does better. The last bound is the rapidity ceiling. For a loop that merely rotates it reduces to the standard interferometric scaling, linear in the duration, and for a loop whose rapidity peaks at $\rho_*$ it grows by at most the factor $e^{2\rho_*}$.

Loops with $\rho > 0$ come in closed form from a deformation of the harmonic prototype $\theta_0 = \sin(2\omega t)/2\omega$, $\omega = \pi/\tau$, which gives a constant field. Multiplying it by a positive polynomial in $\sin^{2}2\omega t$ that equals one at the origin keeps the zeros of $\theta_0$ and their unit slopes, and therefore keeps every member of the family a smooth loop. At degree one,

$$ \theta_{\lambda} = \left(1 + \lambda\sin^{2}2\omega t\right)\theta_0, \qquad \frac{\sqrt{14}-8}{10} \;\leq\; \lambda \;\leq\; \frac{1+\beta_0^{-1}}{6} , $$ {#eq:family}

where the window on $\lambda$ is exactly the set of deformations for which $\lvert\beta_\lambda\rvert \leq 1$ and $\beta_0 = 4\omega^{2}$.

![The design chain for the family of degree one at $\tau = 4\pi$, on the branch $\lambda \leq 0$. Panel a, the design function $\theta_\lambda$ for $\lambda = 0$, $-0.2$ and the endpoint $-0.426$ of the window. The deformation contracts the arches and leaves the zeros where they are, with unit slope. Panel b, the elastic coefficient obtained from $\theta$ with @eq:theta, which just reaches $\beta = -1$ at the endpoint. Panel c, the external flux that the bias line must apply. Panel d, the rapidity of the propagator, which vanishes at both ends of the cycle.](figures/design.svg){width="494" height="374" alt="Four panels showing the design function, the elastic coefficient, the external flux and the rapidity over one cycle for three members of the family"}

The useful branch is $\lambda < 0$. Each loop evaluated on its own matched signal gains over the prototype a factor of 1.29 at $\lambda = -0.2$, of 2.01 at $\lambda = -0.4$ and of 2.17 at the endpoint $\lambda = (\sqrt{14}-8)/10$, where the peak rapidity is $\rho_* = 1.31$, i.e. a transient parametric gain of 11.3 dB. The positive branch loses, down to 0.68 at $\lambda = 5/6$. The endpoint of the window is where $\lvert\beta\rvert$ first reaches one, and the window therefore already locates the optimum. The matched signal reaches 73 to 77% of the rapidity ceiling along the family. Discretising the optimal field into 16 constant segments and rescaling their durations to restore closure gives the same rapidity and an enhancement of 2.29 with $\lvert\beta\rvert \leq 0.75$, which shows that smooth and stitched constructions agree.

![Panel a, enhancement along the family of degree one across the whole window, each loop on its own matched signal. The solid curve is the sharp bound of @eq:bounds, attained exactly and normalised to its value at $\lambda = 0$, and the dashed curve the rapidity ceiling normalised the same way. Panel b, the smallest eigenvalue of the output covariance (solid) and its lower bound (dashed) against the damping, for three members of the family. Both leave the vacuum value $\tfrac12$ only beyond $\kappa\tau \sim 10^{-2}$, and the vertical line marks the operating point of a realistic device.](figures/bound.svg){width="494" height="226" alt="Enhancement rising on the negative branch of the family up to about two, and the smallest eigenvalue of the output covariance against the damping"}

## Losses and a second law {#open}

A real oscillator loses photons to its environment at a rate $\kappa$. The mean of the state then evolves with the damped propagator $e^{-\kappa(t-t_0)/2}u(t,t_0)$, which weights the response towards the end of the cycle, and the covariance follows a Lyapunov equation. For a loop that merely rotates, the vacuum is a fixed point of the dissipation. For a loop that squeezes, the bath injects excess noise while the gain is on, measured by the dissipative exposure

$$ \eta = \kappa\int_{t_0}^{T}\!\mathrm{d}t\;\left(\cosh2\rho - 1\right) . $$ {#eq:exposure}

The noise that remains from the initial vacuum, at least $\tfrac12 e^{-\kappa(T-t_0)}$ in every quadrature, bounds the inverse covariance, and the rapidity ceiling of @eq:bounds then splits into what a rotation achieves and what the gain adds,

$$ \mathcal{F}_{\kappa} \;\leq\; 4\,e^{\kappa(T-t_0)}\,\lVert\tilde s_{\kappa}\rVert^{2}\left[(T-t_0) + \frac{\eta}{\kappa}\right] , $$ {#eq:secondlaw}

where $\lVert\tilde s_\kappa\rVert^{2}$ is the energy of the signal weighted by the damping. The inequality has the shape of a second law. The first term is what a loop that merely rotates already achieves, and the second is the gain, paid for in proportion to the noise that the bath injects while it lasts. A bath at finite temperature multiplies $\eta$ by $2\bar n + 1$, with $\bar n$ the mean number of thermal photons, and leaves the bound valid. The squeezing being transient matters here, since a continuously squeezed protocol accumulates the exposure over the whole cycle while the loop confines it to the time spent at high rapidity.

![The loop at the endpoint of the window compared with Ramsey and with Ramsey on a squeezed state, at $\tau = 4\pi$, each protocol on its own matched signal. Panel a, the Fisher information relative to Ramsey against the damping. The squeezed protocols start higher and fall steeply, the loop decays far more slowly, and the three have converged by $\kappa\tau \sim 1$. Panel b, the rate of Fisher information against the time spent preparing the state, relative to Ramsey at $\kappa\tau = 0.1$. The loop needs no preparation and its rate does not change, while the squeezed protocols cross below it at $t_{\rm prep} = 0.92\,\tau$ and $1.74\,\tau$.](figures/comparison.svg){width="494" height="226" alt="Fisher information relative to Ramsey against damping for the loop and two squeezed protocols, and the rate of Fisher information against preparation time"}

Without damping the loop gains a factor of 2.17 over Ramsey, against 7.94 for Ramsey on a squeezed state of 9 dB and 100 at 20 dB. The squeezed protocols fall away as the bath fills the stretched quadrature, however, and at $\kappa\tau = 0.1$ they stand at 3.25 and 4.63 against 1.69 for the loop. Counting the time to prepare a squeezed state for every cycle, they fall below the loop once that time exceeds $0.92\,\tau$ and $1.74\,\tau$. The comparison favours the squeezed protocols, since their preparation is assumed free of losses. The loop is not a rival of the squeezed state, in any case. A squeezed initial state composes with it, and the same 9 dB laid on a loop beat 9 dB on Ramsey by the same factor of 2.17.

## Feasibility and open questions {#limits}

For a device with $\omega_0/2\pi = 6$ GHz and $E_{\rm J}^{\max}/E_{\rm C} = 10^{3}$, a loop of duration $\tau = 4\pi$ lasts 0.33 ns, and a programme of six segments asks the bias line for frequencies near 9 GHz, more than a flux line coupled at DC usually delivers. A longer loop lowers the operating frequency and the bandwidth together. At $\tau = 16\pi$ the loop lasts 1.3 ns and needs about 2 GHz, while $\lvert\beta\rvert$ stays far above the limit of the quadratic approximation. An internal quality factor of $10^{5}$ gives $\kappa\tau \sim 10^{-4}$, deep in the regime where the losses barely matter, and at 20 mK the bath holds about $6\times10^{-7}$ thermal photons.

Closure is the entire mechanism, and the gain $e^{2\rho_*}$ that amplifies the signal amplifies any error in the amplitude of the pump by the same amount. Flux noise of the $1/f$ kind leaves a closure error below $10^{-3}$, but a closure of $10^{-2}$ at $\rho_* \simeq 1$ asks for a calibration of the pump amplitude at one part in $10^{4}$. This is the heaviest demand the protocol makes. The requirement relaxes in proportion to the closure one accepts, and the whole burden gathers into a single scalar that one calibration sweep fixes. The anharmonicity is the other limit. At $\rho_* = 1.31$ the quartic term of the Josephson potential reaches about 15% of the quadratic one at the peak of the squeezing, for a fraction of the cycle, and a device with $E_{\rm J}^{\max}/E_{\rm C} = 100$ would confine the family to $\lambda$ near zero by @eq:window.

Nothing in the construction is specific to superconducting circuits. It requires a bosonic mode with a quadratic Hamiltonian whose stiffness can be varied in time, a signal that couples to one quadrature and a homodyne measurement. In a trapped ion the mode is the motion in the trap and the stiffness of the trap plays the role of $\beta$. Modulation of this kind has been used to amplify the motion of a single ion [11]. Frequencies near 1 MHz lengthen the loop to microseconds and ease the demand on the bandwidth by three orders of magnitude, while the quartic part of the trap potential takes the place of the Josephson cosine in @eq:window. In an optical parametric amplifier the variable along which the state evolves is the position inside the crystal, and a loop becomes a poling pattern that returns the transfer matrix of the medium to the identity at the output face.

The work is theoretical, and demonstrating a loop on a device, extending the polynomial construction to protocols of odd parity, solving the variational problem of maximising the Fisher information at fixed entropy, and lifting the design formula to networks of sensors with several parameters remain open.

## Code {#code}

The scripts that produce the computed figures of the paper are on Zenodo [12]. The module `loopkit.py` contains the propagator, the family of degree one, the Gram matrix and the three bounds, the matched signal and the covariance of the open system. The scripts `fig1.py` and `figs.py` produce the figures shown here.

## References

1. J. Fuentes Aguilar, *Quantum sensing with a driven oscillator that returns to the vacuum*, Discover Quantum Science 2, 44 (2026). [10.1007/s44464-026-00048-2](https://doi.org/10.1007/s44464-026-00048-2)
2. S. L. Braunstein, C. M. Caves, *Statistical distance and the geometry of quantum states*, Phys. Rev. Lett. 72, 3439 (1994).
3. C. M. Caves, *Quantum-mechanical noise in an interferometer*, Phys. Rev. D 23, 1693 (1981).
4. N. F. Ramsey, *A molecular beam resonance method with separated oscillating fields*, Phys. Rev. 78, 695 (1950).
5. B. Mielnik, *Global mobility of Schrödinger's particle*, Rep. Math. Phys. 12, 331 (1977).
6. B. Mielnik, *Evolution loops*, J. Math. Phys. 27, 2290 (1986).
7. J. Fuentes, *Quantum control operations with fuzzy evolution trajectories based on polyharmonic magnetic fields*, Scientific Reports 10, 22256 (2020).
8. J. Fuentes, *Unraveling soft squeezing transformations in time-variant elastic fields*, Dynamics 3, 299 (2023).
9. B. Mielnik, J. Fuentes, *Conceptual problems in quantum squeezing*, in Geometric Methods in Physics XL, 413, Springer (2024).
10. A. Monras, *Phase space formalism for quantum estimation of Gaussian states*, arXiv:1303.3682 (2013).
11. S. C. Burd, R. Srinivas, J. J. Bollinger et al., *Quantum amplification of mechanical oscillator motion*, Science 364, 1163 (2019).
12. J. Fuentes Aguilar, *Code for: Quantum sensing with a driven oscillator that returns to the vacuum*, Zenodo, [10.5281/zenodo.22252217](https://doi.org/10.5281/zenodo.22252217) (2026).
