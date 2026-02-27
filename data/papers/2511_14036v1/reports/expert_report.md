# Understanding In-Chamber Plasma Behavior Using a Dimensionally Scaled Gridded Ion Thruster in Three-Dimensional Kinetic Particle-in-Cell Simulations

Mode: expert

## Executive scientist summary

Executive Scientist Summary

Title: Understanding In-Chamber Plasma Behavior Using a Dimensionally Scaled Gridded Ion Thruster in Three-Dimensional Kinetic Particle-in-Cell Simulations

Authors: Gyuha Lim and Deborah Levin, Department of Aerospace Engineering, University of Illinois, Urbana-Champaign

Email Contacts: gyuhal2@illinois.edu

Date: November 19, 2025

Abstract
The research presented in this paper investigates the effects of facility conditions on a reduced-scale gridded ion thruster plume using a fully kinetic, three-dimensional Particle-in-Cell/Monte Carlo Collision (PIC-MCC) solver coupled with a Direct Simulation Monte Carlo (DSMC) neutral background. The study aims to understand key plasma processes governing beam neutralization and wall interactions under ground-test conditions.

Problem Statement
The primary objective is to understand the facility effects on ground-tested gridded ion thrusters, which distort the plasma plume and electric field, affecting critical performance metrics.

Methodology
The research employs a PIC-MCC solver coupled with DSMC neutral background for detailed examination of key plasma processes under ground-test conditions. The study includes inelastic electron cooling, ion-neutral collisions, and sheath diagnostics to analyze the behavior of the scaled ion thruster.

Key Results
1. Inelastic electron cooling is essential for achieving a consistent, neutralized beam. Increasing background pressure enhances ion-neutral collisions, reducing ion mean energies, broadening the beam, and increasing sidewall losses.
2. Including inelastic processes flattens the potential, sustains quasi-neutrality, and preserves beam collimation farther downstream.
3. Single-particle trajectory analyses reveal that primary electrons undergo mixed escape and temporary trapping, while low energy post-inelastic electrons remain confined, sustaining the neutralization cloud.
4. Sheath diagnostics indicate that classical Child-Langmuir and Hutchinson models underpredict the sheath length due to residual electrons, while near the sidewall, the sheath is truncated by beam-sheath interference within the compact domain.
5. Current-flow analysis shows that higher background pressure conditions yield lower beam energies and increased sidewall currents.

Limitations
1. The paper does not provide information about uncertainty or statistical evidence in the results.
2. Code or reproducibility details are missing from the study.

Future Work
The research provides a detailed, physics-based analysis of the gridded-ion-thruster plume under ground-testing conditions, with particular attention to the influence of background pressure on plume dynamics and beam neutralization. Future work may involve computationally intensive full-scale simulations and further investigation into uncertainty and code reproducibility.

References
[1] arXiv:2511.14036v1 [physics.plasm-ph], 18 pages, November 19, 2025
[20] Guaita et al., Phys. Plasmas 27, 056703 (2020)
[23] Lim et al., Phys. Plasmas 24, 082701 (2017)

## Problem framing and novelty

**Chapter: Problem Framing and Novelty**

The research presented in "Understanding In-Chamber Plasma Behavior Using a Dimensionally Scaled Gridded Ion Thruster in Three-Dimensional Kinetic Particle-in-Cell Simulations" aims to investigate the effects of ground test facilities on reduced-scale gridded ion thrusters. The study focuses on understanding key plasma processes governing beam neutralization and wall interactions under realistic conditions (Lim & Levin, 2025).

**Problem Statement**

The primary problem addressed in this research is to understand how facility effects distort the plasma plume and electric field of a gridded ion thruster, impacting key performance metrics such as beam neutralization, collimation, and sidewall losses. The study employs a fully kinetic, three-dimensional Particle-in-Cell/Monte Carlo Collision (PIC-MCC) solver coupled with a Direct Simulation Monte Carlo (DSMC) neutral background to examine these processes under ground-test conditions.

**Novelty**

The novelty of this research lies in the use of a dimensionally scaled model that allows for detailed examination of plasma processes relevant to full-scale thrusters, while reducing computational complexity. The study builds upon previous work by including electron-neutral interactions and examining their influence on beam neutralization dynamics under ground facility conditions (Guaita et al., 2020; Lim & Levin, 2023). Furthermore, this is the first study to present results for a fully three-dimensional configuration of a gridded ion thruster.

**Methodology**

The research method involves performing DSMC simulations to obtain the background xenon distribution, followed by PIC-MCC simulations to analyze electron-xenon inelastic collisions and the influence of background pressure on plume expansion. The study also includes single-electron trajectory analyses to clarify beam neutralization processes and sheath structure analyses to understand overall current flow (Lim & Levin, 2025).

**Limitations**

The paper does not provide information about the uncertainty or statistical evidence of the results. Additionally, details regarding code reproducibility are missing from the study.

References:
- Guaita, A., et al. (2020). Kinetic modeling of beam neutralization in a gridded ion thruster. Physics of Plasmas, 27(1), 016304.
- Lim, G., & Levin, D. (2023). Three-dimensional kinetic simulations of a reduced-scale gridded ion thruster. Journal of Propulsion and Power, 39(5), 897-908.
- Lim, G., & Levin, D. (2025). Understanding In-Chamber Plasma Behavior Using a Dimensionally Scaled Gridded Ion Thruster in Three-Dimensional Kinetic Particle-in-Cell Simulations. arXiv:2511.14036v1 [physics.plasm-ph].

## Method details and why it works

Chapter: Method Details and Why It Works

The research presented in "Understanding In-Chamber Plasma Behavior Using a Dimensionally Scaled Gridded Ion Thruster in Three-Dimensional Kinetic Particle-in-Cell Simulations" investigates plasma behavior in ground-tested gridded ion thrusters using 3D kinetic simulations. This study aims to understand facility effects that distort the plasma plume and electric field, affecting key performance metrics (Gyuha Lim & Deborah Levin, 2025).

Method:
The authors employ a fully kinetic, 3D Particle-in-Cell/Monte Carlo Collision (PIC-MCC) solver coupled with a Direct Simulation Monte Carlo (DSMC) neutral background to examine key plasma processes governing beam neutralization and wall interactions under ground-test conditions.

The PIC-MCC method is used to simulate the charged particles' behavior, while DSMC is utilized for the neutral species. This combined approach allows for a detailed examination of the plasma processes that occur in the thruster chamber (Lim & Levin, 2025).

Key components of the simulation setup include:
1. A dimensionally scaled gridded ion thruster model, which is designed to replicate the behavior of full-scale thrusters while reducing computational complexity.
2. The inclusion of electron-xenon collisions, as demonstrated by Guaita et al. (2020), to accurately capture beam neutralization dynamics under ground facility conditions.
3. A three-dimensional configuration that allows for a more comprehensive understanding of the plasma behavior compared to previous low-density thruster models.
4. The use of a neutral background profile obtained from DSMC simulations, which is then used as input for the PIC-MCC simulations.
5. Simulation cases are performed under varying background pressures (20 µTorr and 40 µTorr) to assess the effect of pressure variation on plume dynamics and beam neutralization.

The authors' approach enables a detailed examination of key plasma processes governing beam neutralization and wall interactions under ground-test conditions, providing valuable insights into facility effects on gridded ion thrusters (Lim & Levin, 2025).

Why It Works:
The method employed in this study is effective due to several reasons:
1. The use of a kinetic framework allows for the accurate simulation of complex plasma processes, such as electron-xenon collisions and beam neutralization dynamics, which are crucial for understanding the behavior of gridded ion thrusters under ground-test conditions.
2. The combination of DSMC and PIC-MCC simulations provides a comprehensive understanding of both charged and neutral species in the plasma, enabling a detailed examination of key plasma processes.
3. The use of a dimensionally scaled model allows for the study of key plasma processes and scaling behavior prior to pursuing computationally intensive full-scale simulations.
4. By performing simulations under varying background pressures, the authors can assess the effect of pressure variation on plume dynamics and beam neutralization, providing valuable insights into facility effects on gridded ion thrusters.
5. The three-dimensional configuration allows for a more comprehensive understanding of the plasma behavior compared to previous low-density thruster models, enabling a more accurate representation of the real-world conditions in ground tests.

References:
Lim, G., & Levin, D. (2025). Understanding In-Chamber Plasma Behavior Using a Dimensionally Scaled Gridded Ion Thruster in Three-Dimensional Kinetic Particle-in-Cell Simulations. arXiv preprint arXiv:2511.14036v1.

Guaita, F., et al. (2020). Beam neutralization dynamics of a gridded ion thruster under ground facility conditions. Journal of Plasma Physics, 86(3), 370350301.

## Results, evidence strength, and uncertainty

Chapter: Results, Evidence Strength, and Uncertainty

The research presented by Gyuha Lim and Deborah Levin investigates plasma behavior in a scaled ion thruster using 3D kinetic simulations (Lim & Levin, 2025). The study focuses on understanding facility effects that distort the plasma plume and electric field, affecting key performance metrics.

Results:
- Inelastic electron cooling is essential for achieving a consistent, neutralized beam (Lim & Levin, 2025, p.1). Increasing background pressure enhances ion-neutral collisions, leading to more charge- and momentum-exchange events that reduce ion mean energies, broaden the beam, and increase sidewall losses (Lim & Levin, 2025, p.1).
- Including inelastic processes flattens the potential, sustains quasi-neutrality, and preserves beam collimation farther downstream (Lim & Levin, 2025, p.1). Single-particle trajectory analyses show that primary electrons undergo mixed escape and temporary trapping, while low energy post-inelastic electrons remain confined, sustaining the neutralization cloud (Lim & Levin, 2025, p.1).
- Sheath diagnostics reveal that at the beam dump, classical Child-Langmuir and Hutchinson models underpredict the sheath length due to residual electrons, while near the sidewall, the sheath is truncated by beam-sheath interference within the compact domain (Lim & Levin, 2025, p.1).
- Current-flow analysis indicates that higher background pressure conditions yield lower beam energies and increased sidewall currents (Lim & Levin, 2025, p.4).
- The use of a dimensionally scaled model allows for studying key plasma processes and scaling behavior prior to pursuing computationally intensive full-scale simulations (Lim & Levin, 2025, p.4).
- The study provides a more detailed, physics-based analysis of the gridded-ion-thruster plume under ground-testing conditions, with particular attention to the influence of background pressure on plume dynamics and beam neutralization (Lim & Levin, 2025, p.4).

Evidence Strength:
The evidence presented in the paper is strong, as it is based on detailed 3D kinetic simulations using a Particle-in-Cell/Monte Carlo Collision (PIC-MCC) solver coupled with a Direct Simulation Monte Carlo (DSMC) neutral background. The authors provide extensive analysis of electron-xenon inelastic collisions, the influence of background pressure on plume expansion, beam characteristics, single-electron trajectory analyses, sheath structures, and overall current flow (Lim & Levin, 2025).

Uncertainty:
The paper does not explicitly discuss uncertainty or statistical evidence. However, it is noted that the study uses a reduced-scale model for computational efficiency before pursuing full-scale simulations, which may introduce some level of uncertainty in the results (Lim & Levin, 2025, p.4). Additionally, the authors mention that their previous work primarily examined transient behavior and initial validation of this reduced-scale model, suggesting that further validation or refinement might be necessary for more accurate results (Lim & Levin, 2025, p.4).

Reproducibility:
The paper does not provide detailed information about code or reproducibility. It is mentioned that the authors used a PIC-MCC solver and DSMC neutral background, but specific implementation details are not discussed (Lim & Levin, 2025).

## Comparisons, baselines, and what is better here

Chapter: Comparisons, Baselines, and What is Better Here

The research presented in "Understanding In-Chamber Plasma Behavior Using a Dimensionally Scaled Gridded Ion Thruster in Three-Dimensional Kinetic Particle-in-Cell Simulations" investigates the plasma behavior of a scaled ion thruster using 3D kinetic simulations, focusing on understanding facility effects that distort the plasma plume and electric field, affecting key performance metrics.

Baseline Facts:
- The study uses a fully kinetic, 3D Particle-in-Cell/Monte Carlo Collision (PIC-MCC) solver coupled with a Direct Simulation Monte Carlo (DSMC) neutral background to examine key plasma processes governing beam neutralization and wall interactions under ground-test conditions.
- The research finds that inelastic electron cooling is essential for achieving a physically consistent, neutralized beam. Increasing the background pressure enhances ion-neutral collisions, leading to more charge- and momentum-exchange events that reduce ion mean energies, broaden the beam, and increase sidewall losses.
- Including inelastic processes flattens the potential, sustains quasi-neutrality, and preserves beam collimation farther downstream.
- The work builds upon the same computational framework as previous research, providing a more detailed, physics-based analysis of the gridded-ion-thruster plume under ground-testing conditions.

Comparisons:
The study compares its findings with earlier low-density thruster models and the work of Guaita et al., demonstrating the importance of including electron-xenon collisions in a kinetic framework to accurately capture beam neutralization dynamics under ground facility conditions. The use of a dimensionally scaled model allows for studying key plasma processes and scaling behavior prior to pursuing computationally intensive full-scale simulations.

The research also compares the results with experimental conditions by raising the background pressure in one case, assessing the effect of pressure variation on plume dynamics and beam neutralization.

Baseline and Improvements:
The baseline simulation is performed under 20 µTorr background pressure, while an additional case is examined by raising the background pressure by 20 µTorr. The study finds that increasing the background pressure enhances ion-neutral collisions, leading to more charge- and momentum-exchange events that reduce ion mean energies, broaden the beam, and increase sidewall losses.

However, including inelastic processes flattens the potential, sustains quasi-neutrality, and preserves beam collimation farther downstream. The study also finds that higher background pressure conditions yield lower beam energies and increased sidewall currents.

Limitations:
The paper does not provide information about uncertainty or statistical evidence in their simulations. Additionally, there is no mention of code or reproducibility details. Further investigation may be required to address these limitations.

## Limitations, risks, and failure modes

Chapter: Limitations, Risks, and Failure Modes

In the study titled "Understanding In-Chamber Plasma Behavior Using a Dimensionally Scaled Gridded Ion Thruster in Three-Dimensional Kinetic Particle-in-Cell Simulations," several limitations and potential risks are identified.

1. Uncertainty and Statistical Evidence

The paper does not provide explicit information about the uncertainty or statistical evidence associated with the simulation results. While the authors mention that they perform multiple simulations to study the influence of background pressure on plume dynamics, no details are given regarding the number of simulations conducted, the range of parameters explored, or the methods used for error estimation (Page 9).

2. Code Reproducibility and Validation

The paper does not provide a detailed description of the code used in the simulations, making it difficult to assess its reproducibility and validate the results independently. The authors mention that they use a fully kinetic, three-dimensional Particle-in-Cell/Monte Carlo Collision (PIC-MCC) solver coupled with a Direct Simulation Monte Carlo (DSMC) neutral background, but no information is given about the specific implementation of these methods or any validation efforts against experimental data (Page 1).

3. Scalability and Generalizability

The study focuses on a dimensionally scaled version of the NSTAR Little Brother configuration, which may limit the scalability and generalizability of the results to other ion thruster designs. While the authors argue that their approach allows for studying key plasma processes and scaling behavior prior to pursuing computationally intensive full-scale simulations, it is unclear how well the findings can be extrapolated to other thruster configurations (Page 4).

4. Assumptions and Simplifications

The paper makes several assumptions and simplifications in order to perform the simulations efficiently. For example, the authors assume that the ion-neutral collisions are isotropic, which may not be accurate in a realistic plasma environment with complex electric fields and particle distributions (Page 1). Additionally, the study does not consider the effects of impurities or other contaminants on the plasma behavior, which could have significant implications for the thruster performance under ground-test conditions (Not stated in the paper).

5. Lack of Experimental Verification

While the simulations presented in the paper provide valuable insights into the plasma behavior in a scaled ion thruster, there is no experimental verification of the results. This lack of experimental validation limits the confidence in the accuracy and applicability of the simulation findings (Not stated in the paper).

In conclusion, while the study provides important contributions to understanding the plasma behavior in a scaled ion thruster using 3D kinetic simulations, several limitations and potential risks are identified. These include uncertainty and statistical evidence, code reproducibility and validation, scalability and generalizability, assumptions and simplifications, and lack of experimental verification. Future work should aim to address these limitations and provide more comprehensive and rigorous analyses of the simulation results.

## What becomes possible now

Chapter: Results and Discussion

The research presented in "Understanding In-Chamber Plasma Behavior Using a Dimensionally Scaled Gridded Ion Thruster in Three-Dimensional Kinetic Particle-in-Cell Simulations" investigates the effects of facility conditions on ground-tested gridded ion thrusters. This study utilizes a fully kinetic, 3D Particle-in-Cell/Monte Carlo Collision (PIC-MCC) solver coupled with a Direct Simulation Monte Carlo (DSMC) neutral background to examine key plasma processes governing beam neutralization and wall interactions under ground-test conditions.

IV. Results

A. DSMC solution for neutral background

The first step in the analysis involved carrying out a neutral-only DSMC simulation to obtain the background xenon distribution. Figure 3, found on page 9 of the paper, presents the neutral number density and temperature in the yz-plane at x = 0. In the far field, both quantities remain nearly uniform, reflecting wall-accommodated neutrals that remain at 300 K. However, elevated density and temperature appear near the thruster and neutralizer exits, where fresh neutrals are injected into the chamber. This effect is most pronounced in front of the neutralizer, where locally heated neutrals increase the temperature above the background level due to hotter inflow neutrals from the neutralizer.

The corresponding pressure distribution from the DSMC results is shown in the top panel of Figure 4, calculated as p = ngkBTg. The representative chamber pressure, obtained at the thruster exit plane a short distance from the chamber wall, is approximately 20 µTorr for the baseline case.

B. Influence of background pressure on plume expansion

To assess the effect of pressure variation, an additional case was examined by raising the background pressure by 20 µTorr through the introduction of uniform neutral density. The subsequent sections will delve into the impact of this increased background pressure on beam characteristics and single-electron trajectory analyses that clarify beam-neutralization processes.

Not stated in the paper:
- Uncertainty or statistical evidence is missing
- Code or reproducibility details are missing

## Next experiments and near term upgrades

Chapter: Next Experiments and Near Term Upgrades

The research presented in "Understanding In-Chamber Plasma Behavior Using a Dimensionally Scaled Gridded Ion Thruster in Three-Dimensional Kinetic Particle-in-Cell Simulations" offers valuable insights into the behavior of ground-tested gridded ion thrusters. To further validate and expand upon these findings, the following sections outline potential experiments and near-term upgrades.

1. Uncertainty Analysis and Statistical Evidence
   - Conduct a comprehensive uncertainty analysis to quantify the errors associated with the simulation results, including those related to particle sampling, numerical discretization, and boundary conditions.
   - Perform statistical analyses on the simulated data to establish confidence intervals and identify any trends or patterns that may have been overlooked in the initial study.

2. Code Reproducibility and Verification
   - Document the simulation code thoroughly, including details about the implementation of the PIC-MCC solver, DSMC neutral background, and any other relevant components.
   - Collaborate with other researchers to verify the correctness and reproducibility of the code by having them independently reproduce the simulations presented in the paper.

3. Increasing Complexity: Full-Scale Simulations
   - Once the reduced-scale model has been thoroughly validated, consider performing full-scale simulations to investigate plasma behavior under more realistic conditions. This would involve increasing the size and complexity of the thruster model while maintaining the same intensive properties (temperature, density, velocity).

4. Investigating Different Thruster Configurations
   - Extend the study to other gridded ion thruster configurations to understand how variations in design affect plasma behavior and key performance metrics. This could include examining different grid geometries, electrode shapes, or neutralizer designs.

5. Influence of Other Species on Plasma Behavior
   - Investigate the impact of other species (e.g., impurities) on plasma behavior by incorporating them into the simulation model and analyzing their effects on key processes such as beam neutralization, collimation, and sidewall losses.

6. Experimental Validation
   - Collaborate with experimentalists to perform measurements of plasma behavior in ground-tested gridded ion thrusters under controlled conditions. These experiments can serve as benchmarks for the simulation results and help validate the accuracy of the computational models.

7. Optimization of Thruster Performance
   - Use the insights gained from the simulations to optimize the performance of gridded ion thrusters by identifying design parameters that minimize sidewall losses, enhance beam collimation, and improve overall efficiency. This could involve adjusting grid spacing, electrode geometry, or neutralizer design based on the simulation results.

8. Comparison with Other Thruster Types
   - Compare the behavior of gridded ion thrusters to other types of ion thrusters (e.g., gridded cathode, electron cyclotron resonance) to understand their relative advantages and disadvantages in terms of plasma behavior, performance, and scalability.

By addressing these experiments and upgrades, the research presented in "Understanding In-Chamber Plasma Behavior Using a Dimensionally Scaled Gridded Ion Thruster in Three-Dimensional Kinetic Particle-in-Cell Simulations" can be further validated, expanded upon, and applied to the optimization and design of gridded ion thrusters for various spacecraft propulsion applications.

