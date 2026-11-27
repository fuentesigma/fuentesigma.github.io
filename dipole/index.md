---
title: The excess in the dipole of the counts of quasars is not caused by our motion
year: 2026
description: The dipole of the redshifts of the 1.3 million quasars of Quaia, corrected for dust and for the selection of the quasars, compared with the dipole of their counts. A single velocity for both is rejected at 4.4 standard deviations.
summary: The dipole in the counts of distant quasars is two to four times larger than our motion predicts. A faster motion would also shift the redshifts of the same quasars. Once corrected for dust and for their selection, the redshifts of the 1.3 million quasars of Quaia show that it does not.
image: figures/overview.png
image_alt: Sky maps of the mean redshift of the Quaia quasars and the dependence of the redshifts on dust
date: 2026-11-27
updated: 2026-11-27
---

The dipole in the counts of distant quasars exceeds by a factor of two or more the dipole that our motion at $370\,\mathrm{km\,s^{-1}}$ with respect to the cosmic microwave background predicts. A motion also shifts the redshifts of the quasars, whereas a dipole in the distribution of matter or an error in the counts leaves them unchanged. This entry measures the dipole of the redshifts of the 1.3 million quasars of Quaia and compares it with the dipole of their counts. Once the redshifts are corrected for dust and for the selection of the quasars, the two dipoles cannot come from a single velocity, and the excess of the counts is therefore not caused by our motion. The code that produces every number below is public [12].

## Two dipoles from one motion {#motion}

The cosmic microwave background (CMB) is warmer by about one part in a thousand in one direction of the sky than in the opposite one. This dipole is commonly attributed to our motion at $370\,\mathrm{km\,s^{-1}}$ relative to the rest frame of the CMB [11]. If the interpretation holds, the same motion must leave two further imprints on distant sources. The first is in their counts. Aberration shifts the apparent position of every source towards the direction of our motion, and the Doppler effect brightens the sources ahead of us and dims those behind us. A catalogue limited in flux then contains more sources ahead of us than behind us, by the factor $1+\vec D\cdot\hat n$ with [1]

$$ \vec D = \left[2 + x(1+\alpha)\right]\vec\beta, \qquad \vec\beta = \vec v/c . $$ {#eq:eb}

Here $x$ is the slope of the number of sources at the flux limit of the catalogue and $\alpha$ the spectral index of the sources. The factor 2 comes from aberration and the term $x(1+\alpha)$ from the Doppler shift of the fluxes, which lifts some sources ahead of us above the limit and pushes some behind us below it. The second imprint is in the redshifts, which are slightly lower ahead of us and slightly higher behind us [2],

$$ 1+z_{\rm obs} = (1+z)\left(1-\vec\beta\cdot\hat n\right) . $$ {#eq:doppler}

The dipoles in the counts of radio sources and of the quasars of the CatWISE2020 catalogue are at least twice as large as @eq:eb predicts [3]. Either we move faster than the CMB indicates, or matter has a dipole on the largest scales, or the catalogues carry systematic errors that their corrections miss. The counts alone cannot tell these explanations apart, and in CatWISE2020 the dipole of the counts even changes with the choice of corrections by about as much as its excess [4]. The redshifts of the same quasars can tell them apart, since a dipole of matter or an error of the counts changes how many quasars we see in each direction without shifting their redshifts. If our motion causes the excess, the dipole of the counts and the dipole of the redshifts must give the same velocity. This entry carries out that test.

## Quaia and the templates {#data}

Quaia [5] is the only catalogue of quasars over the whole sky with a redshift for every object. It contains 1,295,502 quasars brighter than $G=20.5$ in the optical band of Gaia, selected from the candidates of the third data release of Gaia with the help of unWISE, a reprocessing of the infrared images of WISE. Each redshift is estimated from the low resolution spectra of Gaia and from the infrared colours, with a median of $z\approx1.5$.

Quaia also provides a selection function, the fraction of quasars expected to be detected in each direction, built from six maps of the conditions that hinder the detection of a quasar. These templates trace the dust of the Milky Way, the density of stars seen by Gaia, the depth of Gaia, the density of sources seen by unWISE, the number of exposures of WISE, which follows the scanning pattern of the satellite, and the Magellanic Clouds. Each template $t_k$ is standardised to $T_k = (t_k-\mu_k)/\sigma_k$ over the positions of the quasars, which makes a fitted coefficient read as the change produced by one standard deviation of the template across the catalogue.

Systematic effects are strongest near the Galactic plane, where dust and stars are densest. The dipoles are therefore measured more than $30^\circ$ from the plane and where at least half of the quasars are expected to be detected. This region holds 894,847 quasars, about 69% of the catalogue, and every measurement is repeated more than $40^\circ$ from the plane as a check. Finally, 231,371 of the Quaia quasars also have a spectroscopic redshift from the first data release of DESI [6], which serves below to separate the errors of the Quaia redshifts from the selection of the quasars.

## Why the redshifts depend on direction {#templates}

The redshift $z_i$ of quasar $i$ in direction $\hat n_i$ is modelled as

$$ \ln(1+z_i) = a + \sum_{k=1}^{6} c_k\,T_k(\hat n_i) - \vec\beta\cdot\hat n_i + \epsilon_i , $$ {#eq:model}

where $a$ is a constant, $c_k$ the coefficient of each template, $\vec\beta$ the dipole and $\epsilon_i$ a residual with zero mean. By @eq:doppler a motion shifts $\ln(1+z)$ by $-\vec\beta\cdot\hat n$ whatever the redshift, which is why the model uses $\ln(1+z)$ and not $z$. The constant, the coefficients and the dipole are fitted by least squares. The correction by the templates then consists in subtracting the fitted $\sum_k \hat c_k T_k$ from every $\ln(1+z_i)$.

The redshifts depend strongly on direction. One standard deviation in the dust or in the density of sources of unWISE lowers $\ln(1+z)$ by 0.013, each at $13\sigma$, and the scanning pattern of WISE raises it at $9\sigma$. More than $30^\circ$ from the plane, the tenth of the quasars with the most dust has a mean $\ln(1+z)$ lower by 0.016 than the tenth with the least. Our motion shifts $\ln(1+z)$ by only 0.0012 ahead of us and by the same amount behind us, which makes the effect of dust 6.5 times larger than the signal sought.

![Dependence of the Quaia redshifts on direction. Panel a, mean $\ln(1+z)$ relative to its average, in Galactic coordinates centred on the Galactic Centre and smoothed over $12^\circ$. The band along the plane holds too few quasars and is left blank. Panel b, the same map as predicted by the templates alone. Panel c, mean $\ln(1+z)$ of the quasars matched to DESI against dust, with their Quaia redshifts in blue and their DESI redshifts in black. The arrows divide the decrease of the Quaia redshifts into the part caused by the selection and the part caused by the errors of the redshifts, and the shaded band marks the largest shift that our motion produces. Panel d, component towards the Galactic Centre of the velocity from the uncorrected dipole of the redshifts, measured (blue) and predicted by the templates (red) in several subsamples, with the corrected dipole as the green diamond.](figures/overview.png){width="1455" height="1084" alt="Two sky maps of the mean redshift of the Quaia quasars, measured and predicted by the templates, a plot of the mean redshift against dust for Quaia and DESI, and a plot of the velocity towards the Galactic Centre in several subsamples"}

A mean redshift that changes with a template can have two origins. The Quaia redshifts may be biased in some directions, for example where dust reddens the spectra. The population of selected quasars may also change with direction even if every redshift were exact, since the depth of Gaia and of unWISE varies across the sky and quasars at different redshifts have different magnitudes and colours. The DESI redshifts tell the two apart. For each matched quasar, the difference between its Quaia and its DESI value of $\ln(1+z)$ is the error of the Quaia redshift, whereas the DESI value can depend on direction only through the selection. With $\hat y^{\rm Q}$ and $\hat y^{\rm D}$ the values predicted by the templates for the Quaia and for the DESI redshifts of the matched quasars, the share of the selection in the dependence on the templates is

$$ F_{\rm sel} = \frac{{\rm Cov}\left(\hat y^{\rm Q},\hat y^{\rm D}\right)}{{\rm Var}\left(\hat y^{\rm Q}\right)} . $$ {#eq:fsel}

Each origin accounts for about one half, with $F_{\rm sel} = 48\%$ and a 68% interval of 43 to 55%. The errors of the redshifts are mostly catastrophic failures, i.e. Quaia redshifts far from the true ones, which make up 18% of the matched quasars and grow more frequent with dust and towards the faint limit of the catalogue. Excluding them reduces the dependence of the errors on dust from $-0.0063$ to $-0.0005$ per standard deviation. The selection follows instead the depth and the crowding of unWISE. Quasars at higher redshift are fainter in the infrared, and fewer of them enter the catalogue where unWISE is shallower, which lowers the mean redshift there even when every redshift is exact.

Without the failures the Quaia redshifts follow a change of the true redshift almost exactly, with a response of 0.99. With them, the response measured against DESI is $r = 0.909\pm0.003$. A motion would therefore appear in the Quaia redshifts reduced by the factor $r$, and every fitted $\vec\beta$ is divided by $r$ before it is compared with a velocity.

## The dipole of the redshifts {#zdipole}

Without the correction, the dipole of the redshifts of the whole catalogue gives a velocity of $1383\pm143\,\mathrm{km\,s^{-1}}$, $11^\circ$ from the Galactic Centre and nearly four times our motion, as also found by Singal [8]. In every subsample, split by Galactic latitude, by declination or by magnitude, the dipole points towards the Galactic Centre, and the dipole that the templates alone predict lies within $3^\circ$ to $18^\circ$ of it. The uncorrected dipole is an imprint of the Milky Way and of the surveys, not of a motion.

Over the whole sky the correction overshoots, because near the plane the redshifts depend on the templates in a way that is not linear whereas the correction is. Simulated skies show the same overcorrection. Each of them keeps the position and the magnitude of every quasar and permutes the redshifts at random among quasars with similar values of the templates, which preserves the measured dependence on the templates. The clustering of the quasars is added from linear theory, together with our motion. More than $30^\circ$ from the plane the bias of the correction on 200 such mocks falls to $69\pm13\,\mathrm{km\,s^{-1}}$, small against the scatter of $147\,\mathrm{km\,s^{-1}}$ of the corrected dipole from one mock to the next.

In that region, after the subtraction of the bias, the corrected dipole has a component of $-80\pm190\,\mathrm{km\,s^{-1}}$ along the CMB dipole. The error comes from a jackknife, which removes one large region of the sky at a time and refits the dipole on the rest. It exceeds the scatter of the mocks because it also contains the systematic error left in the redshifts, which the mocks lack. Since the Quaia redshifts respond with $r = 0.91$, our motion would appear in the measured dipole as $336\,\mathrm{km\,s^{-1}}$, and a velocity of $800\,\mathrm{km\,s^{-1}}$, the value that the counts of CatWISE2020 require if read as a motion, as $727\,\mathrm{km\,s^{-1}}$. The measured component lies $2.2\sigma$ below the first and $4.3\sigma$ below the second. More than $40^\circ$ from the plane it is $-300\pm240\,\mathrm{km\,s^{-1}}$, $2.7\sigma$ and $4.3\sigma$ below the same values. The corrected redshifts allow a velocity close to our motion and exclude $800\,\mathrm{km\,s^{-1}}$.

## The counts and the redshifts disagree {#joint}

The number $N_p$ of quasars in each pixel $p$ of the sky is fitted with the Poisson model

$$ \langle N_p\rangle = S_p^{\,\kappa}\exp\Big[a_N + \vec D\cdot\hat n_p + \sum_k d_k\,T_k(p)\Big] , $$ {#eq:counts}

with three choices of correction. The first uses the six templates and $\kappa=0$, the second the selection function $S_p$ of Quaia with $\kappa = 1$ and no template, and the third both. The slope of the number of quasars at $G = 20.5$ gives $x = 1.05$, and the median spectral index from the photometry of Gaia is $\alpha = 0.68$. The factor in @eq:eb is then 3.8, and our motion predicts an amplitude $D_{\rm kin} = 0.0046$.

The measured amplitudes are 2.4 to 3.9 times this prediction, with directions $20^\circ$ to $57^\circ$ from the CMB dipole. More than $40^\circ$ from the plane the amplitude agrees with the 0.011 that Mittal et al. [7] measured with the same cut. Read as a velocity through @eq:eb, the amplitudes require a component along the CMB dipole between 670 and $1190\,\mathrm{km\,s^{-1}}$. If our motion caused the whole dipole of the counts, the velocity $\vec v_N$ from the counts would equal the velocity $\vec v_z$ from the corrected redshifts, and their difference $\Delta\vec v = \vec v_N - \vec v_z$ would have zero mean. The test of a single velocity is

$$ \chi^2 = \Delta\vec v^{\,\rm T}\,C_\Delta^{-1}\,\Delta\vec v $$ {#eq:chi2}

for three degrees of freedom. The covariance $C_\Delta$ comes from a jackknife that removes each region from both fits at once, which keeps the correlation between the two dipoles of the same quasars.

| Region | Correction | $D/D_{\rm kin}$ | $v_N$ | $v_z$ | $v_N - v_z$ | $\chi^2$ |
| --- | --- | --- | --- | --- | --- | --- |
| $\lvert b\rvert>30^\circ$ | templates | 3.9 | +1191 | −88 | $+1279\pm369$ | 23.1 |
| | selection function | 3.9 | +781 | −88 | $+868\pm280$ | 29.2 |
| | both | 3.5 | +798 | −88 | $+885\pm286$ | 23.1 |
| $\lvert b\rvert>40^\circ$ | templates | 2.6 | +908 | −326 | $+1234\pm347$ | 19.7 |
| | selection function | 2.6 | +674 | −326 | $+1000\pm325$ | 17.3 |
| | both | 2.4 | +728 | −326 | $+1054\pm334$ | 16.3 |

The velocities in the table are components along the CMB dipole in $\mathrm{km\,s^{-1}}$, and the errors of the difference come from the jackknife. In each of the twelve combinations of region, correction and size of the regions of the jackknife, $\chi^2$ lies between 14 and 29. A jackknife is only approximate, and the value of the data is therefore compared with 400 mocks of both the counts and the redshifts that contain our motion and nothing else. The clustering of their counts is taken from the corrected counts of the data, which also carries any flaw of the catalogue into the mocks and widens their scatter. In these mocks both dipoles recover our motion without bias. Their $\chi^2$ reaches at most 19.1, and none of them reaches the 23.1 of the data with the templates more than $30^\circ$ from the plane. With the covariance of the mocks, the difference along the CMB dipole is $1280\pm290\,\mathrm{km\,s^{-1}}$, 4.4 times its error.

![Test of a single velocity. Panel a, components along the CMB dipole of the velocities from the counts (squares) and from the corrected redshifts (circles), for two regions of the sky and three corrections of the counts, with the errors of the jackknife. The solid line marks our motion and the dashed line $800\,\mathrm{km\,s^{-1}}$. Panel b, distribution of $\chi^2$ over the 400 mocks that contain our motion alone, with the distribution for three degrees of freedom as the dashed curve. The vertical line is the value of the data with the templates more than $30^\circ$ from the plane.](figures/joint.svg){width="691" height="270" alt="Velocities from the counts lying far above the velocities from the redshifts in six configurations, and a histogram of chi squared from the mocks lying entirely below the value of the data"}

Since the dipole of the counts of CatWISE2020 changes with the corrections, the test is repeated with every subset of the six templates, 64 in all, applied to both the counts and the redshifts. The difference along the CMB dipole stays between $+990$ and $+2700\,\mathrm{km\,s^{-1}}$, and with every subset the probability that a single velocity produces the data is below 0.01. For the counts to come from our motion alone, the factor in @eq:eb would have to lie between 8.0 and 12.1 instead of 3.8, i.e. the selection in the infrared, which @eq:eb ignores, would have to more than double it.

The excess of the dipole of the counts is therefore not caused by our motion. Our motion is a property of the observer and not of a catalogue, and a velocity of $800\,\mathrm{km\,s^{-1}}$ would appear in the redshifts of Quaia as much as in the counts of CatWISE2020. The result thus also excludes our motion as the cause of the excess of CatWISE2020, whose quasars have no redshifts.

## Limitations and next steps {#limits}

A systematic error of about $110\,\mathrm{km\,s^{-1}}$ remains in the corrected redshifts. It is estimated in two independent ways, from the excess of the error of the jackknife over the error of the mocks and from the power of the corrected map of $\ln(1+z)$ at $\ell = 2$ and 3, which agree. Ferreira and Marra [9] found an offset of the same size between the two Galactic caps of eBOSS, whose redshifts are spectroscopic, and a residual of this order is therefore not a peculiarity of Quaia. With this residual, no number of quasars separates 800 from $370\,\mathrm{km\,s^{-1}}$ by more than $3.9\sigma$ or detects our motion by more than $3.4\sigma$. A detection of our motion at $5\sigma$ requires a residual of about $55\,\mathrm{km\,s^{-1}}$ and five to ten times more quasars than Quaia, a goal for the catalogues that the fourth data release of Gaia will produce. Gaia DR4 should reduce the catastrophic failures, since more observations of each source give spectra with less noise. It will not remove the effect of the selection, which exists even for exact redshifts.

The test excludes our motion as the cause of the excess but cannot exclude by itself a dipole in the distribution of matter. A dipole of the Universe would not depend on how the counts of one catalogue are corrected. The amplitude of the dipole of the counts of Quaia, however, falls from 3.9 to 2.4 times the prediction of our motion as the corrections grow and the cut in latitude tightens. This points to a selection of the quasars in the infrared that the templates do not describe, rather than to a dipole of matter.

The comparison with DESI covers only part of the sky and is limited to $0.8<z<3.5$. The model of the errors extends it to the rest of the sky through the templates. The selection of the quasars is identified through its dependence on the templates and through tests of the limit in flux, of the cuts on the colours and of the depth in the infrared, but it is not modelled from the candidates of Gaia DR3 before the cuts of Quaia.

Wu and Xia [10] quote an error three times smaller for a similar number of quasars, with an estimator that fits the dipole in many thin shells of redshift. Applied to Quaia, shells cut in the observed redshift absorb the Doppler shift into their own means and lose the signal, and shells cut in a redshift corrected for a trial velocity give no preferred velocity on mocks with a known motion. An independent check of that precision would be useful. The estimator used here, a single shell, needs no assumption on the distribution of the redshifts.

## Code and data {#code}

All data used are public, namely the Quaia catalogue, the catalogues of quasars of DESI DR1 prepared for studies of clustering, and the sample of quasars of CatWISE2020 of Secrest et al. [3]. The code that produces every number and figure of the paper is on Zenodo [12].

## References

1. G. F. R. Ellis, J. E. Baldwin, *On the expected anisotropy of radio source counts*, MNRAS 206, 377 (1984).
2. T. Nadolny, R. Durrer, M. Kunz, H. Padmanabhan, *A new way to test the cosmological principle: measuring our peculiar velocity and the large scale anisotropy independently*, JCAP 11, 009 (2021).
3. N. J. Secrest, S. von Hausegger, M. Rameez et al., *A test of the cosmological principle with quasars*, ApJL 908, L51 (2021).
4. M. Bashir, P. Chingangbam, S. Appleby, *The CatWISE2020 quasar dipole: a reassessment of the cosmic dipole anomaly*, ApJ, in press, arXiv:2511.00822 (2025).
5. K. Storey-Fisher et al., *Quaia, the Gaia-unWISE quasar catalog: an all-sky spectroscopic quasar sample*, ApJ 964, 69 (2024).
6. DESI Collaboration, *Data Release 1 of the Dark Energy Spectroscopic Instrument*, AJ 171, 285 (2026).
7. V. Mittal, O. T. Oayda, G. F. Lewis, *The cosmic dipole in the Quaia sample of quasars: a Bayesian analysis*, MNRAS 527, 8497 (2024).
8. A. K. Singal, *Solar peculiar motion inferred from dipole anisotropy in redshift distribution of quasars appears to lie along the Galactic Centre direction*, Scientific Reports 15, 31805 (2025).
9. P. da Silveira Ferreira, V. Marra, *Tomographic redshift dipole: testing the cosmological principle*, JCAP 09, 077 (2024).
10. Y.-W. Wu, J.-Q. Xia, *Measuring peculiar velocity and tomographic redshift dipole with DESI DR1 catalogs*, Phys. Rev. D 114, 043544 (2026).
11. Planck Collaboration, *Planck 2018 results. I. Overview and the cosmological legacy of Planck*, A&A 641, A1 (2020).
12. J. Fuentes Aguilar, *Code for: The excess in the dipole of the counts of quasars is not caused by our motion*, Zenodo, version 2.0, [10.5281/zenodo.24280105](https://doi.org/10.5281/zenodo.24280105) (2026).
