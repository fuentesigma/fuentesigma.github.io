---
title: Evolving the dark universe as a single wave (ψDM)
year: 2014 – 2026
description: A pseudospectral and finite difference solver for the cosmological Schrödinger–Poisson equations, with adaptive mesh refinement, MPI and GPU support. It grew out of a master's thesis written in 2014.
summary: A solver for the Schrödinger–Poisson equations in an expanding universe. The root grid is integrated by a pseudospectral method and the refined patches by finite differences, on GPUs and across MPI ranks. It began as my master’s thesis at CINVESTAV-IPN and has been rebuilt since.
image: figures/soliton_formation_poster.png
image_alt: Soliton core formed from the collapse of eight clumps of wave dark matter
date: 2026-09-16
updated: 2026-11-27
---

A solver for the Schrödinger–Poisson equations in an expanding universe, written to follow the formation of structure on large scales when the dark matter is an ultralight boson. The simulation starts from the matter power spectrum at redshift 1000 and evolves the wavefunction of the dark matter until it collapses into halos with solitonic cores. The root grid is integrated by a pseudospectral method and the refined patches by finite differences, on GPUs and across MPI ranks. The project began in 2014 as my master's thesis at CINVESTAV-IPN, Mexico. Since then I have rebuilt the code and tested it systematically.

## Wave dark matter and its equations {#model}

It is well known that the cold dark matter (CDM) model reproduces the distribution of matter in the universe on large scales. Its predictions on the scale of galaxies are, however, less satisfactory. On the one hand, collisionless simulations produce halos with a cusp of density at the centre, whereas the rotation curves of many dwarf galaxies are consistent with cores of constant density. On the other hand, the same simulations predict more subhalos than the satellites observed around the Milky Way.

Wave dark matter, also called fuzzy dark matter or ψDM, addresses these discrepancies with a boson of mass $m \sim 10^{-22}\,\mathrm{eV}$ [3, 5], whose de Broglie wavelength is of the order of a kiloparsec. At the occupation numbers found in galaxies the dark matter is described by a classical field $\psi$ that obeys the Schrödinger–Poisson equations [7]. Quantum pressure suppresses gravitational collapse below the Jeans length, and every halo develops a stationary core, the soliton, embedded in an envelope of interference granules [1, 2]. A simulation must therefore resolve the local de Broglie wavelength everywhere in the volume, which is the reason for the adaptive grids described [below](#numerics).

In comoving coordinates $\mathbf{x}$ with scale factor $a(t)$, the field obeys the Schrödinger equation with a gravitational potential $\Phi$ sourced by the density contrast $\delta$,

$$ \ii\hbar\,\frac{\partial\psi}{\partial t} = -\frac{\hbar^2}{2 m a^2}\,\lap\psi + m\,\Phi\,\psi, \qquad \lap\Phi = \frac{4\pi G\,\bar\rho_{m0}}{a}\,\delta, \qquad \delta = \frac{|\psi|^2}{\avg{|\psi|^2}} - 1 . $$ {#eq:e1}

and the background is a flat ΛCDM universe whose expansion rate is

$$ H(a) = H_0\,E(a), \qquad E(a) = \sqrt{\Omega_{m0}\,a^{-3} + \Omega_{\Lambda 0}} . $$ {#eq:e2}

Every physical constant can be removed from these equations by a choice of units. Time is measured by $\dd\tau = \dd t/(a^2 T_0)$, lengths in units of $L_0$, and the mean density is normalised to unity, with

$$ T_0 = \Big(\tfrac{3}{2}H_0^2\,\Omega_{m0}\Big)^{-1/2}, \qquad L_0 = \sqrt{\hbar\,T_0/m}, \qquad V = \frac{a\,m\,T_0}{\hbar}\,\Phi, \qquad \avg{|\psi|^2} = 1 . $$ {#eq:e3}

In these units @eq:e1 becomes

$$ \ii\,\frac{\partial\psi}{\partial\tau} = -\frac12\lap\psi + a\,V\,\psi, \qquad \lap V = |\psi|^2 - 1, \qquad \frac{\dd a}{\dd\tau} = \frac{a^3\,E(a)}{\sqrt{3\,\Omega_{m0}/2}} . $$ {#eq:e4}

Cosmology enters the dynamics only through the factor $a$ in front of the potential and through the evolution of $a(\tau)$. For $m = 8\times10^{-23}\,\mathrm{eV}$, $H_0 = 70\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$ and $\Omega_{m0}=0.27$, the unit of comoving length is $L_0 = 23.2$ kpc and the unit of time is $T_0 = 21.9$ Gyr.

The Madelung substitution $\psi = \sqrt{\rho}\,e^{\ii S}$ turns @eq:e4 into a continuity equation and an Euler equation with an additional term, the quantum pressure,

$$ \partial_\tau\rho + \nabla\!\cdot(\rho\,\nabla S) = 0, \qquad \partial_\tau \nabla S + (\nabla S\cdot\nabla)\nabla S = -a\,\nabla V + \nabla\!\left(\frac{\lap\sqrt\rho}{2\sqrt\rho}\right). $$ {#eq:e5}

Linearising @eq:e5 about a homogeneous background gives the Jeans wavenumber $k_J = (16\pi G\rho\, m^2/\hbar^2)^{1/4}$. Modes with $k < k_J$ grow and modes with $k > k_J$ oscillate. The [initial conditions](#engine) impose the resulting suppression of power on small scales.

The evolution conserves the mass $M=\int|\psi|^2$ and, in a static box, the energy $E = \int \big(\tfrac12|\nabla\psi|^2 + \tfrac12 V|\psi|^2\big)$. The equations are also invariant under the scaling

$$ \psi(\mathbf{x},t) \;\to\; \lambda^2\,\psi(\lambda\mathbf{x},\,\lambda^2 t) \quad\Longrightarrow\quad \rho_c\,r_c^4 = C \;\;\text{for every soliton,} $$ {#eq:e6}

which gives the [test without free parameters](#results) of the soliton.

## Discretisation and adaptive refinement {#numerics}

The Hamiltonian of @eq:e4 is the sum of a kinetic term, diagonal in Fourier space, and a potential term, diagonal in real space. Strang splitting [8] exploits this by applying half a potential kick, a full kinetic drift and a second half kick,

$$ \psi^{n+1} = e^{-\ii\, a V^{\ast}\,\Delta\tau/2}\; \mathcal{F}^{-1}\!\Big[e^{-\ii\, k^2\Delta\tau/2}\,\mathcal{F}\big[e^{-\ii\, aV^n\Delta\tau/2}\,\psi^n\big]\Big] . $$ {#eq:e7}

Every factor in @eq:e7 has unit modulus, which makes each step unitary. The potential $V^\ast$ of the second kick is computed from the density after the drift. Since a kick changes only the phase of $\psi$ and leaves $|\psi|$ untouched, $V^\ast$ is already the potential at the end of the step. This keeps the scheme symmetric and of second order, whereas reusing $V^n$ would reduce it to first order. The test bench measures a convergence order $p = 2.00$.

```python file="engine/solvers.py" role="root grid" lang="python"
def strang_step(psi, k2_torch, V, a, d_tau, *, potential):
    dt_half = d_tau / 2.0

    psi = _kick(psi, V, a, dt_half)          # psi * exp(-i a V dt/2)
    psi = _drift(psi, k2_torch, d_tau)       # exact in Fourier space

    # V from the post-drift density: without this the scheme is first order
    if potential is not None:
        V = potential(torch.abs(psi) ** 2)

    return _kick(psi, V, a, dt_half)
```

On the periodic root grid the drift is exact in Fourier space for any $\Delta\tau$, and the Poisson equation reduces to a division,

$$ \hat V(\mathbf{k}) = -\frac{\widehat{\rho - \bar\rho}(\mathbf{k})}{k^2}, \qquad \hat V(\mathbf{0}) = 0 , $$ {#eq:e8}

where the mode $k=0$ is set to zero. In a periodic volume the mean density is the cosmological background, whose effect is already contained in $a(\tau)$.

At this point it is convenient to clarify that refined patches are subdomains of a larger grid. They are not periodic, and a Fourier transform on a patch would couple opposite faces. On patches the kinetic step uses instead the Laplacian on a stencil of seven points, with Dirichlet ghost cells interpolated from the parent level, and it is advanced with the Crank–Nicolson scheme

$$ \Big(1 + \tfrac{\ii\Delta\tau}{2} H_h\Big)\psi^{n+1} = \Big(1 - \tfrac{\ii\Delta\tau}{2} H_h\Big)\psi^{n}, \qquad H_h\psi_{ijk} = -\frac{1}{2\Delta x^2}\Big(\textstyle\sum_{\rm 6\,nb}\psi - 6\,\psi_{ijk}\Big). $$ {#eq:e9}

The discrete operator $H_h$ is Hermitian. The Crank–Nicolson update is its Cayley transform and is therefore unitary, as the spectral step is. With $\alpha = \ii\Delta\tau/4\Delta x^2$ the update of a single cell reads

$$ (1+6\alpha)\,\psi^{n+1}_{ijk} - \alpha\!\sum_{\rm nb}\psi^{n+1} \;=\; (1-6\alpha)\,\psi^{n}_{ijk} + \alpha\!\sum_{\rm nb}\psi^{n} . $$ {#eq:e10}

The implicit system is solved by red–black Gauss–Seidel iteration, which on the GPU amounts to two masked array updates. Successive overrelaxation with $\omega > 1$ diverges for this complex and weakly diagonally dominant system, and the simulation uses $\omega = 1$.

```python file="engine/level.py, Level.kinetic_dirichlet (simplified)" role="refined patch" lang="python"
alpha = 1j * d_tau / (4.0 * dx2)
rhs   = (1.0 - 6.0 * alpha) * psi_old + alpha * neigh_old
denom = 1.0 + 6.0 * alpha

for it in range(max_iter):
    for mask in (red_mask, black_mask):
        neigh_new  = sum_of_six_neighbours(psi_new_pad)
        psi_jacobi = (rhs + alpha * neigh_new) / denom
        psi_int[mask] = psi_jacobi[mask]          # omega = 1, SOR diverges
    if residual(psi_new_pad).abs().max() < tol:
        break
```

The spatial discretisation introduces an error of dispersion at short wavelengths. For a plane wave the discrete frequencies are

$$ \omega_h = \frac{2}{\Delta x^2}\sum_{d}\sin^2\!\frac{k_d\Delta x}{2}, \qquad \omega_{\rm CN} = \frac{2}{\Delta\tau}\arctan\!\Big(\frac{\omega_h\,\Delta\tau}{2}\Big), $$ {#eq:e11}

to be compared with the exact value $k^2/2$. At the timestep used in the simulation the temporal error is negligible and the stencil dominates. A wave sampled by four cells per wavelength ($k\Delta x = \pi/2$) has a phase velocity 19% below the exact value and a group velocity 36% below it. For this reason the refinement criterion below requires at least four cells per de Broglie wavelength.

![Phase error of the kinetic operator along one axis. The spectral root grid is exact. On patches the error is set by the stencil of seven points, and Crank–Nicolson at $\Delta\tau = 0.265\,\Delta x^2$ adds a negligible contribution.](figures/dispersion.svg){width="560" height="280" alt="Ratio of numerical to exact dispersion versus k dx for spectral, finite-difference and Crank-Nicolson schemes"}

Every level advances with the timestep

$$ \Delta\tau = \min\!\left(\frac{4\,C_K}{3\pi}\,\Delta x^2,\;\; \frac{2\pi\,C_W}{a\,\max|V|}\right), \qquad C_K = 0.625,\;\; C_W = 0.3 . $$ {#eq:e12}

The first bound resolves the fastest kinetic rotation of the phase on the grid, and the second limits the phase added by a single potential kick. Since $\Delta\tau \propto \Delta x^2$, halving the cell size multiplies the number of steps by four, which is why refined levels are subcycled. The scale factor is integrated with a Runge–Kutta method of fourth order, in substeps that keep $\Delta a/a \le 2\%$.

The mesh is refined adaptively, and a cell is flagged for refinement when any of the three indicators in the table exceeds its threshold. The flags are dilated by one cell and grouped into blocks of 32³ cells. Each flagged block spawns a child level with twice the resolution, up to six levels.

| Criterion | Condition | Purpose |
| --- | --- | --- |
| de Broglie | $\lvert \nabla S\lvert  = \big\lvert \operatorname{Im}(\nabla\psi/\psi)\big\lvert  > \dfrac{2\pi}{N_\lambda\,\Delta x}$, $N_\lambda = 4$ | at least four cells per local wavelength (fig. 1) |
| Density | $\rho > 4\,\bar\rho$ | resolution in collapsed regions regardless of the phase |
| Löhner [6] | $\sqrt{\dfrac{\sum_d (f_{i+1}-2f_i+f_{i-1})^2}{\sum_d (\lvert f_{i+1}-f_i\lvert +\lvert f_i-f_{i-1}\lvert )^2+\epsilon}} > 0.5$ | normalised curvature of $\rho$, $\operatorname{Re}\psi$ and $\operatorname{Im}\psi$, sensitive to sharp interference fringes |

At most 30% of the blocks are refined, chosen in order of the number of flagged cells. The hierarchy is rebuilt every 500 root steps.

A child level advances in $n_{\rm sub} = \lceil \Delta\tau_{\rm parent}/\Delta\tau_{\rm child}\rceil$ substeps. At substep $j$ its ghost cells are trilinear interpolations of the parent, weighted in time between the old and the new state of the parent,

$$ \psi_{\rm ghost} = \mathcal{I}\big[(1-\theta)\,\psi_{\rm parent}^{n} + \theta\,\psi_{\rm parent}^{n+1}\big], \qquad \theta = \frac{j+\tfrac12}{n_{\rm sub}} . $$ {#eq:e13}

The child does not solve a Poisson equation of its own. Its potential is the interpolated potential of the parent plus a correction sourced by the density that the parent grid cannot resolve,

$$ V_{\rm child} = \mathcal{I}[V_{\rm parent}] + \mathcal{P}\big[\rho_{\rm child} - \mathcal{I}[\rho_{\rm parent}]\big] . $$ {#eq:e14}

After each step of the parent the fine solution is restricted to the parent grid. Each coarse cell receives the mean density of its $2^3$ children and the phase of their mean amplitude,

$$ \psi_{\rm coarse} = \frac{\avg{\psi_{\rm fine}}}{|\avg{\psi_{\rm fine}}|}\,\sqrt{\avg{|\psi_{\rm fine}|^2}} . $$ {#eq:e15}

This restriction conserves mass by construction but loses part of the information on the phase, as the [limitations](#limits) explain.

## Engine and cosmological interface {#engine}

The engine is written in PyTorch, and the same code runs on NVIDIA GPUs, Apple silicon and CPUs. When CUDA is available the kick, drift and Poisson kernels are compiled with `torch.compile`. Physics, numerics and parallelism live in separate modules, each of which can be tested in isolation.

| Module | Content |
| --- | --- |
| `engine/cosmology.py` | unit system, growth rate, velocity scale of Zel'dovich, interpolation of $P(k)$ |
| `engine/grids.py` | meshes, $k^2$, Gaussian random field for the initial wavefunction |
| `engine/solvers.py` | spectral Poisson solver, kick and drift kernels, Strang step |
| `engine/level.py` | grid level with ghost cells, Crank–Nicolson kinetic step and restriction |
| `engine/amr.py` | refinement indicators, block patches, hierarchy rebuild |
| `engine/simulation.py` | time integration with timestep control, subcycling, scale factor and output |
| `engine/halos.py` | halo finder, soliton and NFW fits, physical units |
| `engine/parallel/` | MPI communicator, slab domain, distributed FFT, ghost exchange, HDF5 I/O |
| `run.py` and `bench.py` | command interface (`status`, `preflight`, `check`, `bigbang`) and test bench |

In MPI runs the volume is divided into slabs along $z$, one per rank. The three dimensional FFT is computed in stages. A two dimensional FFT in $(x,y)$ is applied to each slab, a single `Alltoallv` redistributes the data into slabs along $x$, and a one dimensional FFT is applied along $z$. The inverse transform undoes these operations in reverse order. With a single rank the layer reduces to `torch.fft.fftn`, and the test bench verifies that both paths give identical results.

Before a run starts, `python run.py preflight` prints every setting together with the derived quantities, namely the simulation units, the cell size, the Nyquist wavenumber, a lower bound on the number of steps, the memory required and the list of known open issues. The test bench groups its tests into seven independent layers, from the FFT primitives to the halo catalogues, which allows an error to be traced to the layer where it originates.

All physical input is defined in five dataclasses in `run.py`, and the solver derives from them every quantity in simulation units. The two that hold the cosmology and the box are reproduced below in abridged form. The table follows each cosmological parameter from its definition to the function where it acts.

```python file="run.py" role="cosmology and box" lang="python"
@dataclass
class Cosmology:
    H0_km_s_Mpc: float = 70.0
    Omega_m0:    float = 0.27
    Omega_L0:    float = 0.73
    m_boson_eV:  float = 8.0e-23
    z_ini:       float = 1000.0
    z_final:     float = 0.0
    pk_file:     str   = "ic/psidm_pk_z1000.txt"

@dataclass
class Box:
    L_box_Mpc: float = 4.0
    nx: int = 128;  ny: int = 128;  nz: int = 128
```

| Parameter | Role in the simulation | Default and derived value |
| --- | --- | --- |
| boson mass $m$ | length unit $L_0=\sqrt{\hbar T_0/m}$ | 8×10⁻²³ eV, $L_0$ = 23.2 kpc |
| matter density, Hubble rate $\Omega_{m0},\,H_0$ | time unit $T_0$ and $\dd a/\dd\tau$ | $T_0$ = 21.9 Gyr |
| dark energy $\Omega_{\Lambda 0}$ | $E(a)$ in the expansion and the growth rate | 0.73 |
| box size $L_{\rm box}$ | $L = L_{\rm box}/L_0$, $\Delta x = L/n$ | 4 Mpc, 172.5 $L_0$, $\Delta x$ = 1.35 |
| initial redshift $z_{\rm ini}$ | $a_{\rm ini}$ multiplies $V$ in every kick | 1000, $a$ = 9.99×10⁻⁴ |
| primordial spectrum $P(k)$ | amplitude of $\lvert \psi\lvert $ | CLASS × FDM transfer |
| linear growth rate $f \simeq \Omega_m(a)^{0.55}$ | phase of $\psi$ | vel_scale = 0.0258 |
| virial overdensity $\Delta_c(z)$ | halo boundary in units of $\bar\rho$ | $\Delta_c/\Omega_m$ = 359 at z = 0 (Bryan–Norman) |

The boson mass, the Hubble constant and the matter density enter the simulation through `physical_units` in `engine/cosmology.py`, which returns the units $L_0$ and $T_0$. The class `MPISchrodingerPoisson` in `engine/simulation.py` converts the size of the box to simulation units, evaluates the expansion rate with $\Omega_{\Lambda 0}$ in its method `da_dtau` and advances the scale factor in `advance_a`. The initial redshift fixes the starting scale factor of the root level in `engine/parallel/level.py`. The power spectrum is sampled in `wavefunction_ic` in `engine/grids.py` and in its distributed counterpart `MPILevel._generate_ic`. The growth rate that sets the phase of $\psi$ is computed in `velocities_cosmo` in `engine/cosmology.py`, and the virial overdensity is defined in the class `Units` of `engine/halos.py`.

The initial conditions are generated in four stages. First, the Boltzmann code CLASS [9] computes the CDM power spectrum at z = 1000. This spectrum is then multiplied by the square of the transfer function of Hu, Barkana and Gruzinov for wave dark matter [3], given in @eq:e16. A Gaussian random field with the resulting spectrum is drawn on the grid, and finally the wavefunction is built from this field with @eq:e17.

At the initial redshift wave dark matter differs from CDM by a cutoff in the power spectrum near the Jeans scale at the time of equality between matter and radiation. The transfer function [3] describes this cutoff,

$$ T_F(k) = \frac{\cos x^3}{1+x^8}, \qquad x = 1.61\,m_{22}^{1/18}\,\frac{k}{k_{J,\rm eq}}, \qquad k_{J,\rm eq} = 9\,m_{22}^{1/2}\;\mathrm{Mpc}^{-1} . $$ {#eq:e16}

The Gaussian random field is drawn as $\hat\delta(\mathbf{k}) = \eta_{\mathbf{k}}\sqrt{P(k)\,N/V}$, where $\eta_{\mathbf{k}}$ is complex white noise. The density fixes the modulus of $\psi$, and its phase follows from the linear continuity equation $\partial_\tau\delta = -\lap S$ for the growing mode $\delta \propto D(a)$,

$$ \psi_{\rm ini} = \sqrt{1+\delta}\;e^{\ii S}, \qquad \hat S(\mathbf{k}) = f(a)\,a^2 H(a)\,T_0\;\frac{\hat\delta(\mathbf{k})}{k^2} . $$ {#eq:e17}

The sign of $\hat S$ selects the growing mode. With the opposite sign the velocities excite the decaying mode and linear growth reaches only 0.21 of its correct value. The test bench evolves the output of the generator and recovers $\delta \propto a$ to within 7%.

![Input spectrum `ic/psidm_pk_z1000.txt` for $m_{22}=0.8$. The grey band runs from the fundamental mode to the Nyquist wavenumber of the default box, 4 Mpc with 128³ cells, and contains the whole cutoff.](figures/ic_power_spectrum.svg){width="560" height="300" alt="Wave dark matter power spectrum at z=1000 with a sharp cutoff near 6 per Mpc. The grey band shows the wavenumbers resolved by a 4 Mpc, 128 cubed box"}

The conversion to physical units happens at output. The class `halos.Units` converts densities in code units to $M_\odot\,\mathrm{pc}^{-3}$ and cells to proper kpc at the current $a$. It also computes the virial overdensity of Bryan and Norman [4]. Cores are fitted with the soliton profile in [1],

$$ \Delta_c = 18\pi^2 + 82x - 39x^2, \quad x = \Omega_m(z)-1, \qquad \rho_{\rm sol}(r) = \frac{\rho_c}{\big[1+0.091\,(r/r_c)^2\big]^8} . $$ {#eq:e18}

The halo finder, based on spherical overdensities, smooths the density field before locating peaks, which prevents interference granules from being identified as halos. Each halo is fitted with the soliton profile in the core and with an NFW profile outside it. Fits that reach the edge of the search range, and cores narrower than two cells, are reported as unresolved.

## Results and validation {#results}

The first test, the formation of a soliton, involves no cosmology. Eight Gaussian clumps of wave matter with random phases are placed in a periodic box with $G = 1$. The initial state contains no soliton. The system collapses, relaxes and forms a core at its centre.

The scaling invariance of @eq:e6 gives a prediction without free parameters. The ground state computed by evolution in imaginary time fixes $C = \rho_c r_c^4 = 0.2429$, and any soliton must then satisfy $r_c = (C/\rho_c)^{1/4}$ whatever its mass. The core formed in the simulation is fitted at every snapshot and its radius is compared with this prediction.

The box has a side of 30 code units and 128 cells along each axis. Each of the eight clumps has a mass of 0.6 in code units. The system is evolved up to $t = 120$, which takes 8,760 steps and 36 minutes on the CPU of an Apple M1 Pro. Over the second half of the run the fitted core radius is on average 1.05 times the predicted one, with a standard deviation of 0.06. At the end of the run the soliton holds 59% of the total mass. The total mass departs from its initial value by at most a fraction $2.6\times10^{-13}$, and the total energy by at most $3.7\times10^{-5}$.

![Density profile at $t=120$. The grey band is the independent ground state rescaled to the same $\rho_c$ with @eq:e6, without fitting. Beyond about $3\,r_c$ the profile follows an envelope with logarithmic slope −2.5.](figures/soliton_profile.svg){width="707" height="462" alt="Radial density profile of the formed core with solitonic fit and rescaled ground state overlapping to r of about 3, followed by a power-law envelope"}

![Formation of the soliton from $t = 0$ to $t = 120$. The left panel shows the density integrated along one axis of the box, and the right panel the density in the plane that contains the core. Both use a logarithmic colour scale with the same limits in every frame. The view is shifted periodically to keep the final core at the centre. The lower curve shows the maximum density in the box, whose peaks correspond to successive compressions of the core.](figures/soliton_formation.webp){width="1200" height="860" alt="Animation of eight clumps of wave matter merging into a single dense core that oscillates and becomes surrounded by interference fringes, with a curve of the maximum density over time below"}

![Ratio of the fitted to the predicted core radius at 40 snapshots. The core oscillates after the first collapse, and from then on the ratio stays within about 15% of unity. Over the second half of the run it averages 1.05.](figures/soliton_rc_ratio.svg){width="560" height="260" alt="Fitted core radius over predicted core radius versus time, oscillating around one"}

![Relative drift of mass and energy. Mass is conserved to round-off in double precision. The energy error peaks at each maximum compression of the core and decreases as the core expands.](figures/soliton_conservation.svg){width="560" height="260" alt="Mass drift near 1e-13 and energy drift between 1e-7 and 1e-4 over time"}

| Quantity | Value |
| --- | --- |
| median rms deviation of the core from the soliton profile | 0.055 |
| deviation of $r_c$ at late times from the invariant of the ground state | 4.9% |
| core radius of the reference ground state | 6.0 cells |
| smallest core radius of the formed soliton | 4.4 cells |

The complete pipeline evolves the initial conditions of fig. 2 to redshift zero in a box of 4 Mpc with adaptive refinement enabled. It runs with `python run.py bigbang`, or in parallel with `mpirun -np N python run.py bigbang`. The run writes HDF5 checkpoints, slices of the density, the final matter power spectrum and a catalogue of halos with their core radii and core masses in physical units.

The command `python run.py check` runs 28 tests in seven layers. Each test compares the code with an independent reference, be it an analytic solution, a conservation law, a rate of convergence or the input supplied to the code. The full suite takes 36 s on the CPU of an Apple M1 Pro. The table lists a selection of the tests.

| Test | Result |
| --- | --- |
| Poisson solve against the analytic single-mode potential | relative error 6.0×10⁻⁸ |
| free Gaussian packet spreads at the analytic rate | width 1.4142, exact 1.4142 |
| Strang splitting convergence order | p = 2.00 |
| unitarity over 200 steps (float64) | norm changes by 5.6×10⁻¹⁴ |
| a converged soliton stays stationary in real time | peak density changes by 2.6×10⁻³ |
| kinetic and source coefficients in code units equal 1 | 1.000000, 1.000000 |
| $a(\tau)$ reaches $a=1$ at z = 0 | error 1.4×10⁻⁷ |
| initial velocities excite the growing mode | 1.07 times linear theory |
| restriction from a child conserves mass | relative error 7.4×10⁻⁵ |
| AMR moves a coarse run toward a fine reference | small-scale power from 0.4 to 0.6 of the reference |
| the distributed path on a single rank reproduces the serial solvers | identical to the last bit |
| halo finder recovers an injected soliton | core radius within 0.3%, core mass within 0.7% |
| an unresolved core is reported as unresolved | flagged as unresolved |

## Limitations and next steps {#limits}

The following issues remain open. All but the last are reported by the test bench.

- The soliton test at 128³ sits at the limit of its resolution. At maximum compression the core radius of the formed soliton spans 4.4 cells, against 6.0 cells for the reference ground state. The measured radius agrees with the prediction, but convergence has not been shown at 256³.
- The boundaries of the patches dominate the error of the refinement. After one short step the error on the faces of a child patch is 2.5×10⁻⁴, against 1.1×10⁻⁵ in its interior. A prolongation of higher order into the ghost cells should reduce it.
- Restriction does not preserve the phase exactly. Creating a child and restricting it without any evolution changes $\psi$ by 5.5×10⁻³ while conserving mass. The planned replacement restricts $\operatorname{Re}\psi$ and $\operatorname{Im}\psi$ conservatively and then corrects the norm.
- The default `sigma_delta = 0.05` rescales the initial field to about ten times the amplitude of the loaded $P(k)$, and the evolution turns nonlinear at $z \approx 49$ instead of $z \approx 4$. This setting is meant for short tests. With `sigma_delta = None` the generator reproduces the input amplitude to within 2%.
- The MPI layer has been verified with a single rank only. The exchange of ghost cells between several ranks has not yet been run on a system with `mpi4py`.
- The Bogoliubov solver of the side study in `fdm_qg/` reproduces its analytic references, but its operator for quantum gravity is linear over the reals only. Its eigenvalues require the 2×2 $(u,v)$ formulation before they can be used.

The solver, the test bench and the reproducible soliton test are at [github.com/fuentesigma/psidm-solver](https://github.com/fuentesigma/psidm-solver) under GPL-3.0. On a machine without `mpi4py` the bench there reports 22 passed, 5 warnings and 1 skipped, the skipped test being the path with several ranks. The Bogoliubov side study is not part of that package.

## References

1. H.-Y. Schive, T. Chiueh, T. Broadhurst, *Cosmic structure as the quantum interference of a coherent dark wave*, Nature Physics 10, 496 (2014).
2. H.-Y. Schive et al., *Understanding the core–halo relation of quantum wave dark matter from 3D simulations*, Phys. Rev. Lett. 113, 261302 (2014).
3. W. Hu, R. Barkana, A. Gruzinov, *Fuzzy cold dark matter: the wave properties of ultralight particles*, Phys. Rev. Lett. 85, 1158 (2000).
4. G. L. Bryan, M. L. Norman, *Statistical properties of X-ray clusters: analytic and numerical comparisons*, ApJ 495, 80 (1998).
5. L. Hui, J. P. Ostriker, S. Tremaine, E. Witten, *Ultralight scalars as cosmological dark matter*, Phys. Rev. D 95, 043541 (2017).
6. R. Löhner, *An adaptive finite element scheme for transient problems in CFD*, Comput. Methods Appl. Mech. Eng. 61, 323 (1987).
7. L. M. Widrow, N. Kaiser, *Using the Schrödinger equation to simulate collisionless matter*, ApJ 416, L71 (1993).
8. G. Strang, *On the construction and comparison of difference schemes*, SIAM J. Numer. Anal. 5, 506 (1968).
9. J. Lesgourgues, *The Cosmic Linear Anisotropy Solving System (CLASS) I: Overview*, arXiv:1104.2932 (2011).
