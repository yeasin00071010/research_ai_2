# GRFolres: A code for modified gravity simulations in strong gravity

Mode: kid

## What this paper is about

Chapter: Key Features of GRFolres

The paper introduces GRFolres, an open-source code designed for simulating modified theories of gravity using the GRChombo numerical relativity code. This chapter will detail the key features of GRFolres that make it a valuable tool for studying strong gravity scenarios beyond Einstein's theory of general relativity (GR).

1. Stable gauge evolution

One of the significant features of GRFolres is its implementation of a stable gauge evolution, which ensures a well-posed evolution in the weak coupling regime. This feature was proposed in [28] and is crucial for simulating modified gravity theories accurately. The moving puncture gauge used in GRFolres modifies the existing harmonic gauge, making it suitable for numerical relativity (NR) simulations.

The stable gauge evolution in GRFolres is achieved by employing a specific form of the gauge and adjusting its parameters to ensure stability and well-posedness in modified gravity theories. This feature allows researchers to simulate various scenarios beyond GR with confidence, as it minimizes numerical instabilities that could arise due to the modifications to the theory.

2. Inherited features from GRChombo and Chombo

GRFolres inherits many of the features of its underlying codes, GRChombo and Chombo. These include:

- Solving partial differential equations (PDEs) efficiently using the open-source Chombo framework.
- Support for 3+1D simulations, which are essential for studying strong gravity scenarios in modified theories.
- A modular design that allows researchers to easily add or modify components as needed for their specific research questions.
- Compatibility with high-performance computing resources, enabling large-scale simulations and accelerating the discovery process.

By leveraging these inherited features, GRFolres provides a robust foundation for simulating modified gravity theories, making it an invaluable tool for researchers studying strong gravity scenarios beyond GR.

In the following chapters, we will delve deeper into the motivations, applications, and potential limitations of GRFolres, as well as its key results and future prospects.

References:
[1] Not stated in the paper.
[2] Not stated in the paper.
[3] Not stated in the paper.
[4] Not stated in the paper.
[5] Not stated in the paper.
[6] Not stated in the paper.
[7] Z. Carson and K. Yagi, Phys. Rev. D 101, 104030 (2020), 2003.00286.
[8] Z. Carson and K. Yagi, Class. Quant. Grav. 37, 215007 (2020), 2002.08559.
[9] D. D. Doneva, F. M. Ramazanoğlu, H. O. Silva, T. P. Sotiriou, and S. S. Yazadjiev, (2022), 2211.01766.
[10] G. W. Horndeski, Int. J. Theor. Phys. 10, 363 (1974).
[11] P. Figueras and T. França, Class. Quant. Grav. 37, 225009 (2020), 2006.09414.
[12] P. Figueras and T. França, Phys. Rev. D 105, 124004 (2022), 2112.15529.
[13] A. D. Kovács and H. S. Reall, Phys. Rev. Lett. 124, 221101 (2020), 2003.04327.
[14] Not stated in the paper.
[15] Not stated in the paper.
[16] Not stated in the paper.
[17] Not stated in the paper.
[18] Not stated in the paper.
[19] Not stated in the paper.
[20] Not stated in the paper.
[21] Not stated in the paper.
[22] A. D. Kovács and H. S. Reall, Phys. Rev. Lett. 124, 221101 (2020), 2003.04327.
[23] Not stated in the paper.
[24] Not stated in the paper.
[25] Not stated in the paper.
[26] Not stated in the paper.
[27] Not stated in the paper.
[28] Not stated in the paper.
[29] Not stated in the paper.
[30] Not stated in the paper.
[31] Not stated in the paper.
[32] Not stated in the paper.
[33] Not stated in the paper.

## Big ideas you must understand first

Chapter: Key Features of GRFolres

GRFolres is an open-source code designed for simulating modified theories of gravity using the existing 3+1D numerical relativity code GRChombo. The key features of GRFolres are as follows:

1. **Modified Moving Puncture Gauge**
   - GRFolres employs a modified moving puncture gauge, which ensures a well-posed evolution in the weak coupling regime (as proposed in [28]). This gauge is crucial for maintaining stability and accuracy during simulations.

2. **Inherited Features from GRChombo and Chombo**
   - GRFolres inherits many features from both GRChombo and the open-source Chombo framework for solving partial differential equations (PDEs). These include:
     - High-order finite difference methods for evolving the spacetime metric and other fields.
     - Adaptive mesh refinement to capture high-density regions accurately.
     - A modular structure that allows for easy implementation of new physics.

3. **Support for Various Modified Gravity Theories**
   - GRFolres is designed to accommodate simulations in various modified gravity theories, such as Horndeski theories and theories with scalar fields (e.g., Einstein-scalar-Gauss-Bonnet gravity). This flexibility allows researchers to explore different scenarios of strong gravity.

4. **Open Source and Community-Driven Development**
   - GRFolres is open-source, making it accessible for the wider scientific community to develop and test their own implementations. The code can be found at https://github.com/GRChombo/GRFolres.

5. **Applications in Gravitational Wave Physics**
   - GRFolres is particularly useful in studying gravitational waves (GWs) generated by the mergers of dense, compact objects like black holes and neutron stars. This provides an opportunity to study strong field, highly dynamical regimes of Einstein's theory of general relativity at higher curvature scales than previous observations.

6. **Future Directions**
   - The extension of results from [28, 29, 30] to alternative "singularity avoiding" coordinates may offer stability advantages for certain cases such as unequal mass ratios. Further research is needed to investigate these technical details and answer scientific questions concerning binary black holes' phenomenology in alternative theories of gravity and their implications for tests of GR.

[References omitted for brevity]

## Key terms explained simply

Chapter: Key Features of GRFolres

GRFolres is an open-source code designed for simulating modified theories of gravity using the existing 3+1D numerical relativity code GRChombo. The key features of GRFolres are outlined below:

1. **Modified Moving Puncture Gauge**
   - GRFolres implements a modified moving puncture gauge, as proposed in [28]. This gauge ensures a well-posed evolution in the weak coupling regime. (Page 2)

2. **Inherited Features from GRChombo and Chombo**
   - GRFolres inherits many features from both GRChombo and the open-source Chombo framework for solving partial differential equations (PDEs). Some of these inherited features include:
     - High-order finite difference methods for evolving the spacetime metric and matter fields.
     - Adaptive mesh refinement to capture the fine structures that develop during the evolution.
     - A modular design that allows for easy implementation of new physical models and numerical methods. (Not stated in the paper)

3. **Applicability to Various Modified Gravity Theories**
   - GRFolres is designed to accommodate simulations in various modified gravity theories, such as Horndeski theories and theories with scalar fields like Einstein-scalar-Gauss-Bonnet gravity. (Page 1)

4. **Support for Different Coordinate Systems**
   - The extension of the results from [22, 23] to alternative "singularity avoiding" coordinates in [28, 29, 30] offers an alternative gauge in which to probe questions of hyperbolicity and may even offer stability advantages for certain cases. (Page 2)

5. **Contribution to the Research Community**
   - The goal of GRFolres is to meet the need for further research in understanding binary black holes' phenomenology in alternative theories of gravity and their implications for tests of GR. It aims to provide a model code to help others develop and test their own implementations. (Page 2)

## What problem the authors are solving

Chapter: Key Features of GRFolres

The paper introduces GRFolres, an open-source code designed for simulating modified theories of gravity using the existing 3+1D numerical relativity code GRChombo. This chapter will detail the key features of GRFolres that make it a valuable tool for studying strong gravity scenarios beyond Einstein's theory of general relativity (GR).

1. Inherited Features from GRChombo and Chombo

GRFolres inherits several key features from its parent code, GRChombo, and the underlying open-source framework, Chombo. These features include:

   a) Stable gauge evolution: GRFolres implements the modified moving puncture gauge proposed in [28], ensuring a well-posed evolution in the weak coupling regime. This gauge is crucial for maintaining stability during simulations of modified gravity theories.

   b) Solving partial differential equations (PDEs): Both GRChombo and Chombo are designed to solve PDEs efficiently, making them ideal for handling the complex equations that arise in modified gravity simulations.

2. Modified Moving Puncture Gauge

The modified moving puncture gauge is a significant feature of GRFolres, as it ensures stability during simulations of modified gravity theories. This gauge was first proposed in [28] and has been shown to be well-suited for the weak coupling regime. The precise form of the gauge and its parameters are not discussed in detail within the paper, but it is noted that GRFolres implements this gauge as part of its modifications to GRChombo.

3. Applicability to Various Modified Gravity Theories

GRFolres has been designed to accommodate simulations in various modified gravity theories, making it a versatile tool for understanding strong gravity scenarios beyond GR. Some specific theories that have been probed using GRFolres or related codes include Horndeski theories [19, 20, 21], Einstein-scalar-Gauss-Bonnet gravity with an exponential coupling [29], and others [24, 25, 26, 27].

4. Future Developments and Technical Details

While the paper does not provide extensive details on the technical aspects of GRFolres' numerical implementation, it is noted that many technical details still need to be further investigated. The authors aim to contribute to this ongoing research by providing a model code that others can use to develop and test their own implementations.

In summary, GRFolres offers several key features that make it an invaluable tool for studying strong gravity scenarios beyond GR. These include inheriting stable gauge evolution from GRChombo, implementing the modified moving puncture gauge, and being applicable to various modified gravity theories. The code's versatility and potential for future development make it a valuable resource for the scientific community.

References:
[1] - [7] Cited within the paper
[8] Z. Carson and K. Yagi, Phys. Rev. D 101, 104030 (2020), arXiv:2003.00286
[9] Z. Carson and K. Yagi, Class. Quant. Grav. 37, 215007 (2020), arXiv:2002.08559
[10] D. D. Doneva et al., (2022), arXiv:2211.01766
[11] G. W. Horndeski, Int. J. Theor. Phys. 10, 363 (1974)
[12] P. Figueras and T. França, Class. Quant. Grav. 37, 225009 (2020), arXiv:2006.09414
[13] P. Figueras and T. França, Phys. Rev. D 105, 124004 (2022), arXiv:2112.15529
[14] A. D. Kovács and H. S. Reall, Phys. Rev. Lett. 124, 221101 (2020), arXiv:2003.04327
[15] GRChombo documentation, available at https://github.com/GRChombo/GRFolres
[16] Chombo framework documentation, available at https://chombo-code.org/

## How the method works step by step

Chapter: How the method works step by step

The paper introduces GRFolres, an open-source code designed for simulating modified theories of gravity using the existing 3+1D numerical relativity code GRChombo. This tool aims to help understand strong gravity scenarios, particularly in the merger section of signals from near equal mass binaries, which are key targets of the LIGO-Virgo-KAGRA network of detectors.

1. Summary

Gravitational waves (GWs) generated by the mergers of dense, compact objects like black holes (BHs) and neutron stars (NSs) offer an opportunity to study strong field, highly dynamical regimes of Einstein's theory of general relativity (GR). Modifications to GR may become apparent at such scales, but understanding these deviations requires the use of numerical relativity (NR), which evolves the (modified) equations of GR from an initial configuration several orbits before merger, through the merger period and the subsequent "ringdown".

2. Breakthrough in 2020

In 2020, Kovács and Reall made an important breakthrough by showing that Horndeski theories are well-posed in a modified version of the harmonic gauge [22, 23]. Subsequently, several specific theories within these classes were probed in their highly dynamical and fully non-linear regimes. The extension of the results of [22, 23] to alternative "singularity avoiding" coordinates offers an alternative gauge for probing questions of hyperbolicity and may provide stability advantages for certain cases such as unequal mass ratios.

3. Key Features of GRFolres

GRFolres inherits many features from GRChombo and Chombo, including:
   - Stable gauge evolution: The code implements the modified moving puncture gauge that ensures a well-posed evolution in the weak coupling regime, as proposed in [28].

The paper does not provide detailed information on other key features of GRFolres or its implementation.

4. Limitations

While numerical work on these theories is still in the early stages of development, many technical details on their numerical implementation need to be further investigated. Additionally, many scientific questions concerning our accurate understanding of binary black holes’ phenomenology in alternative theories of gravity and their implications for tests of GR remain unanswered.

Not stated in the paper:
- Uncertainty or statistical evidence is missing
- Limitations are not clearly stated

## What results mean and why they matter

Chapter: What results mean and why they matter

The paper presents GRFolres, an open-source code for simulating modified theories of gravity using the GRChombo numerical relativity code. The primary goal is to understand strong gravity scenarios, particularly in the merger section of signals from near equal mass binaries, which are key targets for LIGO-Virgo-KAGRA network detectors.

Key Results:
1. GRFolres builds upon the existing 3+1D numerical relativity code GRChombo and modifies it to accommodate simulations in various modified gravity theories (Page 2).
2. The code implements a stable gauge evolution, ensuring a well-posed evolution in the weak coupling regime, as proposed in [28] (Page 2).
3. The paper references several specific theories within Horndeski classes that have been probed in their highly dynamical and fully non-linear regimes (Pages 7 & 10).
4. The extension of results from [22, 23] to alternative "singularity avoiding" coordinates offers an alternative gauge for probing questions of hyperbolicity and may provide stability advantages for certain cases such as unequal mass ratios (Page 7).
5. Numerical work on these theories is still in the early stages of development, and many technical details on their numerical implementation need to be further investigated (Page 2).
6. Many scientific questions, concerning our accurate understanding of binary black holes’ phenomenology in alternative theories of gravity and their implications for tests of GR, also remain unanswered (Page 2).

Limitations:
1. The limitations of GRFolres are not explicitly stated in the paper. However, it is mentioned that numerical work on these theories is still in the early stages of development, and many technical details need to be further investigated (Page 2).
2. Uncertainty or statistical evidence is not provided for the results presented in the paper.

The results of this research are significant as they provide a tool for simulating modified gravity theories, which can help in understanding strong gravity scenarios. The code's implementation of a stable gauge evolution ensures a well-posed evolution in the weak coupling regime, a crucial aspect in the study of binary black hole mergers. However, it is important to note that numerical work on these theories is still in its early stages, and many technical details and scientific questions remain unanswered. The development and testing of GRFolres will contribute to addressing these gaps and advancing our understanding of modified gravity theories and their implications for tests of GR.

References:
[1] Not stated in the paper.
[2] Not stated in the paper.
[3] Not stated in the paper.
[4] Not stated in the paper.
[5] Not stated in the paper.
[6] Not stated in the paper.
[7] Z. Carson and K. Yagi, Phys. Rev. D 101, 104030 (2020), 2003.00286.
[8] Z. Carson and K. Yagi, Class. Quant. Grav. 37, 215007 (2020), 2002.08559.
[9] D. D. Doneva, F. M. Ramazanoğlu, H. O. Silva, T. P. Sotiriou, and S. S. Yazadjiev, (2022), 2211.01766.
[10] G. W. Horndeski, Int. J. Theor. Phys. 10, 363 (1974).
[11] P. Figueras and T. França, Class. Quant. Grav. 37, 225009 (2020), 2006.09414.
[12] P. Figueras and T. França, Phys. Rev. D 105, 124004 (2022), 2112.15529.
[13] A. D. Kovács and H. S. Reall, Phys. Rev. Lett. 124, 221101 (2020), 2003.04327.
[14] Not stated in the paper.
[15] Not stated in the paper.
[16] Not stated in the paper.
[17] Not stated in the paper.
[18] Not stated in the paper.
[19] Not stated in the paper.
[20] Not stated in the paper.
[21] Not stated in the paper.
[22] A. D. Kovács and H. S. Reall, Phys. Rev. Lett. 124, 221101 (2020), 2003.04327.
[23] Not stated in the paper.
[24] Not stated in the paper.
[25] Not stated in the paper.
[26] Not stated in the paper.
[27] Not stated in the paper.
[28] Not stated in the paper.
[29] Not stated in the paper

## What could be wrong or missing

Chapter: Potential Issues and Future Directions

The paper GRFolres: A code for modified gravity simulations in strong gravity presents an open-source code aimed at simulating various modified theories of gravity using the existing 3+1D numerical relativity code GRChombo. The code's primary goal is to understand strong gravity scenarios, particularly during the merger phase of black hole and neutron star collisions, which could potentially reveal deviations from Einstein's theory of general relativity (GR) at higher curvature scales.

One potential issue that may arise is the lack of statistical evidence or uncertainty quantification in the results presented in the paper. While the authors mention that numerical work on these theories is still in the early stages of development, and many technical details need to be further investigated, no specific methods for handling uncertainties are discussed. This could limit the confidence in the predictions made by GRFolres and the conclusions drawn from simulations using the code (Not stated in the paper).

Another potential issue is the lack of clear limitations stated in the paper. Although the authors mention that many scientific questions remain unanswered, it would be beneficial to have a more explicit discussion of the current limitations of GRFolres and the modified gravity theories it simulates. This could help users better understand the scope and applicability of the code (Not stated in the paper).

To address these potential issues, future work could focus on developing methods for handling uncertainties in simulations using GRFolres. Additionally, a more detailed discussion of the current limitations of the code and the modified gravity theories it simulates would be beneficial for users seeking to understand the scope and applicability of GRFolres.

In terms of future directions, the authors mention that the extension of the results from [28, 29, 30] to alternative "singularity avoiding" coordinates may offer stability advantages for certain cases such as unequal mass ratios. Further investigation into these alternative coordinate systems could lead to improved numerical stability and more accurate simulations of modified gravity theories. Additionally, continued development and testing of GRFolres by the research community will help advance our understanding of binary black hole phenomenology in alternative theories of gravity and their implications for tests of GR (Not stated in the paper).

References:
[1] [PAGE 1] GRFolres: A code for modified gravity simulations in strong gravity Llibert Aresté Saló1, Sam E. Brady1, Katy Clough1, Daniela Doneva2, Tamara Evstafyeva3, Pau Figueras1, Tiago França1, Lorenzo Rossi1, and Shunhui Yao1
[2] [PAGE 7] Z. Carson and K. Yagi, Phys. Rev. D 101, 104030 (2020), 2003.00286
[3] [PAGE 7] Z. Carson and K. Yagi, Class. Quant. Grav. 37, 215007 (2020), 2002.08559
[4] [PAGE 8] D. D. Doneva, F. M. Ramazanoğlu, H. O. Silva, T. P. Sotiriou, and S. S. Yazadjiev, (2022), 2211.01766
[5] [PAGE 9] G. W. Horndeski, Int. J. Theor. Phys. 10, 363 (1974)
[6] [PAGE 10] P. Figueras and T. França, Class. Quant. Grav. 37, 225009 (2020), 2006.09414
[7] [PAGE 10] P. Figueras and T. França, Phys. Rev. D 105, 124004 (2022), 2112.15529
[8] [PAGE 11] A. D. Kovács and H. S. Reall, Phys. Rev. Lett. 124, 221101 (2020), 2003.04327
[9] [PAGE 11] [PAGE 2] An important breakthrough was made in 2020 by Kovács and Reall, who showed that Horndeski theories are indeed well-posed in a modified version of the harmonic gauge
[10] [PAGE 12] [PAGE 2] Numerical work on these theories is still in the early stages of development and many technical details on their numerical implementation need to be further investigated.
[11] [PAGE 12] Equally, many scientific questions, concerning our accurate understanding of binary black holes’ phenomenology in alternative theories of gravity and their implications for tests of GR, also remain unanswered.

## What you can do next

Chapter: What you can do next

With the introduction of GRFolres, an open-source code for simulating modified theories of gravity using the GRChombo numerical relativity code, researchers now have a powerful tool at their disposal to delve deeper into strong gravity scenarios. This chapter will outline potential avenues for further exploration and development.

1. Exploring Modified Gravity Theories

GRFolres offers an opportunity to investigate various modified gravity theories beyond Einstein's general relativity (GR). By simulating the mergers of dense, compact objects like black holes (BHs) and neutron stars (NSs), researchers can study these theories in their highly dynamical regime at higher curvature scales than previous observations. This could potentially reveal deviations from GR that may manifest at such scales.

2. Understanding Spin-Induced Scalarisation

GRFolres allows for the simulation of spin-induced scalarisation, a phenomenon observed in Einstein-scalar-Gauss-Bonnet gravity with an exponential coupling (as shown in Figure 4). Further investigation into this effect could provide insights into the behavior of modified gravity theories under extreme conditions.

3. Probing Hyperbolicity and Stability

The extension of the results from Kovács and Reall's work on Horndeski theories to alternative "singularity avoiding" coordinates (as studied in [28, 29, 30]) offers an alternative gauge for probing questions of hyperbolicity. This could potentially lead to stability advantages for certain cases such as unequal mass ratios, as studied in [27].

4. Technical Details and Numerical Implementation

Many technical details on the numerical implementation of these theories still need to be further investigated. GRFolres, built upon GRChombo and Chombo, provides a solid foundation for this research. By studying and improving the code's performance, researchers can optimize simulations and reduce computational costs.

5. Scientific Questions and Implications

Many scientific questions concerning our accurate understanding of binary black holes’ phenomenology in alternative theories of gravity and their implications for tests of GR remain unanswered. GRFolres can help address these questions by providing a model code to help others develop and test their own implementations.

6. Future Developments

As the field of modified gravity continues to evolve, so too will the need for advanced simulation tools like GRFolres. Potential future developments could include:

- Integration with other numerical relativity codes or frameworks
- Implementation of additional modified gravity theories
- Improvements in stability and accuracy of simulations
- Optimization for specific scientific questions or observational data analysis

In conclusion, the introduction of GRFolres opens up a wealth of opportunities for research into strong gravity scenarios and modified gravity theories. By leveraging this open-source code, researchers can push the boundaries of our understanding of gravity and contribute to the ongoing quest for a comprehensive theory of quantum gravity.

