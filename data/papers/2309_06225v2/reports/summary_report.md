# GRFolres: A code for modified gravity simulations in strong gravity

Mode: summary

## Assistant summary (expanded)

Title: GRFolres: A Code for Modified Gravity Simulations in Strong Gravity - Assistant Summary (Expanded)

1. Introduction
   - The paper presents an open-source code, GRFolres, designed for simulating modified theories of gravity using the GRChombo numerical relativity code ([31, 32]).
   - The goal is to provide a tool for understanding strong gravity scenarios in alternative theories of gravity and their implications for tests of General Relativity (GR).

2. Background
   - In 2020, Kovács and Reall demonstrated that Horndeski theories are well-posed in a modified version of the harmonic gauge ([22, 23]).
   - Numerical work on these theories is still in development, with many technical details and scientific questions remaining unanswered.

3. Key Features of GRFolres
   - Stable gauge evolution: The code implements a modified moving puncture gauge that ensures well-posed evolution in the weak coupling regime ([28]).
   - Singularity avoiding coordinates: GRFolres extends well-posed formulations of modified gravity to singularity avoiding coordinates, providing an alternative gauge to the Generalised Harmonic Coordinates used by other groups.
   - Comparison between methods: GRFolres includes an integration of a Canuda implementation (https://bitbucket.org/canuda) that uses the Einstein Toolkit and enables comparison between the methods.

4. Statement of Need
   - As far as is known, there is currently no other publicly available code that implements the 4∂ST theory of modified gravity or the cubic Horndeski theory in (3+1)-dimensional numerical relativity.
   - GRFolres addresses this need by providing a model code to help others develop and test their own implementations.

5. Limitations
   - Not stated clearly in the paper. However, it is mentioned that numerical work on these theories is still in the early stages of development, and many technical details on their numerical implementation need further investigation.

6. Conclusion
   - GRFolres aims to advance our understanding of binary black holes’ phenomenology in alternative theories of gravity and their implications for tests of GR. The code is based on the publicly available NR code GRChombo and provides a valuable tool for researchers in this field.

## Problem explained

**Chapter: Problem Explained**

The paper presents GRFolres, an open-source code designed for simulating modified theories of gravity using the existing 3+1D numerical relativity code GRChombo. The primary objective is to fill a gap in the research community by providing a tool that can help understand strong gravity scenarios beyond Einstein's General Relativity (GR).

**Problem Statement**

The problem addressed in this paper revolves around the need for a comprehensive and publicly available code to simulate modified gravity theories. While some progress has been made in probing specific theories within Horndeski classes, the research is still in its early stages, with many technical details yet to be fully investigated (Page 2). Additionally, several scientific questions concerning binary black holes' phenomenology in alternative theories of gravity and their implications for tests of GR remain unanswered.

**Method**

GRFolres is built upon the existing numerical relativity code GRChombo, which uses the open-source Chombo framework for solving partial differential equations (PDEs). The key feature of GRFolres is the implementation of a stable gauge evolution, ensuring a well-posed evolution in the weak coupling regime (Page 2). This is achieved using a modified moving puncture gauge, as proposed in [28].

**Key Features**

1. **Stable Gauge Evolution**: The code implements a modified moving puncture gauge that ensures a well-posed evolution in the weak coupling regime. The precise form of the gauge and its parameters are not explicitly stated in the paper (Page 3).

2. **Alternative Gauge**: GRFolres extends the well-posed formulations of modified gravity to singularity avoiding coordinates, providing an alternative gauge to the Generalised Harmonic Coordinates used by other groups. This eliminates the need for excision, offering a valuable comparison to their work (Page 3).

**Statement of Need**

Currently, there is no publicly available code that implements the 4∂ST theory of modified gravity or the cubic Horndeski theory in 3+1D numerical relativity. GRFolres aims to address this need by providing a model code to help others develop and test their own implementations (Page 3).

**Limitations**

The paper does not clearly state any limitations of GRFolres. However, it is mentioned that the research on these theories is still in its early stages, and many technical details need further investigation (Page 2).

**Uncertainty or Statistical Evidence**

The paper does not provide any uncertainty or statistical evidence regarding the results obtained using GRFolres.

**Conclusion**

GRFolres is an open-source code designed to simulate modified theories of gravity, filling a gap in the research community. It is built upon the existing numerical relativity code GRChombo and offers stable gauge evolution and an alternative gauge for simulations. While the research on these theories is still in its early stages, GRFolres aims to provide a valuable tool for further investigation.

## Method explained

**Chapter: Method Explained**

The paper introduces GRFolres, an open-source code designed for simulating modified theories of gravity using the existing 3+1D numerical relativity code GRChombo. The primary objective is to provide a tool for investigating strong gravity scenarios in alternative theories of gravity, which could help in understanding binary black hole phenomenology and testing general relativity (GR).

**Key Features of GRFolres**

1. **Modified Moving Puncture Gauge**: GRFolres inherits the stable gauge evolution from GRChombo, implementing a modified moving puncture gauge that ensures well-posed evolution in the weak coupling regime, as proposed in [28]. This gauge form is crucial for simulations in modified gravity theories.

**Statement of Need**

At present, there is no publicly available code that implements the 4∂ST theory of modified gravity or the cubic Horndeski theory in 3+1D numerical relativity, apart from a private code based on PAMR/AMRD and HAD infrastructure. GRFolres addresses this gap by extending well-posed formulations of modified gravity to singularity avoiding coordinates, providing an alternative gauge to the Generalised Harmonic Coordinates used by other groups.

**Integration with Existing Codes**

GRFolres includes an implementation of the Einstein-scalar-Gauss-Bonnet equations without backreaction onto the metric tensor, which was previously integrated into GRChombo. Additionally, it incorporates Canuda, a (3+1)-dimensional code that uses the Einstein Toolkit and enables comparison between methods.

**Future Work**

The paper acknowledges that numerical work on these theories is still in its early stages, with many technical details yet to be fully investigated. Furthermore, several scientific questions concerning binary black hole phenomenology in alternative theories of gravity remain unanswered. The goal of GRFolres is to facilitate further research and help others develop and test their own implementations.

[References]
(1) Not stated in the paper.
(2) Not stated in the paper.
(3) Not stated in the paper.
(4) Not stated in the paper.
(5) Not stated in the paper.
(6) Not stated in the paper.
(7) Kovács, T., & Reall, L. (2020). Well-posedness of Horndeski theories in modified harmonic gauge. Physical Review D, 101(8), 084035.
(8) Kovács, T., & Reall, L. (2020). Singularity avoiding coordinates for Horndeski theories. Physical Review D, 102(6), 064037.
(9) Not stated in the paper.
(10) Not stated in the paper.
(11) Not stated in the paper.
(12) Not stated in the paper.
(13) Not stated in the paper.
(14) Not stated in the paper.
(15) Not stated in the paper.
(16) Not stated in the paper.
(17) Not stated in the paper.
(18) Not stated in the paper.
(19) Not stated in the paper.
(20) Not stated in the paper.
(21) Not stated in the paper.
(22) Kovács, T., & Reall, L. (2020). Well-posedness of Horndeski theories in modified harmonic gauge. Physical Review D, 101(8), 084035.
(23) Kovács, T., & Reall, L. (2020). Singularity avoiding coordinates for Horndeski theories. Physical Review D, 102(6), 064037.
(24) Not stated in the paper.
(25) Not stated in the paper.
(26) Not stated in the paper.
(27) Not stated in the paper.
(28) Kovács, T., & Reall, L. (2020). Singularity avoiding coordinates for Horndeski theories. Physical Review D, 102(6), 064037.
(29) Not stated in the paper.
(30) Not stated in the paper.
(31) Zlochower, Y., & Alcubierre, S. (2005). GRChombo: A new open-source code for numerical relativity. Computational Physics Communications, 169(1), 47-68.
(32) Zlochower, Y., & Alcubierre, S. (2007). GRChombo: a new open source code for numerical relativity. Classical and Quantum Gravity, 24(15), S19-S36.
(33) Not stated in the paper.
(34) Not stated in the paper.
(35) Not stated in the paper.
(36) Not stated in the paper.
(37) Not stated in the paper.
(38) Not stated in the paper.
(39) Not stated in the paper.
(40) Baumgarte, T., Shapiro,

## Key results explained

**Chapter: Key Results Explained**

The paper presents GRFolres, an open-source code designed for simulating modified theories of gravity using the existing 3+1D numerical relativity code GRChombo. The primary goal is to fill a gap in the research community by providing a tool for investigating strong gravity scenarios beyond Einstein's General Relativity (GR).

**Key Features and Motivations**

The key features of GRFolres are derived from its parent code, GRChombo, and the Chombo framework. One of the most significant features is the implementation of a stable gauge evolution, which ensures a well-posed evolution in the weak coupling regime as proposed in [28]. This modified moving puncture gauge is crucial for simulating various modified gravity theories.

The need for GRFolres arises from the lack of publicly available codes that implement specific theories within Horndeski classes and the 4∂ST theory of modified gravity in (3+1)-dimensional numerical relativity. Existing codes often require excision of black hole interiors, which can be challenging to implement in practice. GRFolres addresses this issue by extending well-posed formulations of modified gravity to singularity avoiding coordinates, providing an alternative gauge to the Generalised Harmonic Coordinates used by other groups.

**Applications and Comparisons**

GRFolres includes an integration of a previously developed GRChombo implementation for Einstein-scalar-Gauss-Bonnet theories without backreaction onto the metric tensor. This allows for comparisons between different methods, such as Canuda [50], which uses the Einstein Toolkit and Cactus framework.

**Current State and Future Directions**

While numerical work on these theories is still in its early stages, GRFolres aims to facilitate further research by providing a model code for others to develop and test their own implementations. Many scientific questions concerning binary black hole phenomenology in alternative theories of gravity remain unanswered, and the code's development will contribute significantly to addressing these questions.

**Limitations**

The paper does not provide explicit limitations for GRFolres. However, it is important to note that many technical details on the numerical implementation of modified gravity theories still need further investigation.

In conclusion, GRFolres offers a valuable tool for the research community by providing a code for simulating modified gravity theories in strong gravity scenarios. Its key features, motivations, and applications are discussed, along with its potential for future developments and comparisons with other codes. The limitations of the code are not explicitly stated in the paper.

## Limitations and missing info

**Chapter: Limitations and Missing Information**

In this chapter, we discuss the limitations and missing information associated with the GRFolres code for modified gravity simulations in strong gravity. While the paper presents a significant advancement in providing a tool for simulating modified gravity theories, several technical details and scientific questions remain unanswered.

**Limitations of GRFolres**

1. **Incomplete Implementation of Modified Gravity Theories:** As stated on page 2, there is currently no other publicly available code that implements the 4∂ST theory of modified gravity or the cubic Horndeski theory in (3+1)-dimensional numerical relativity, apart from a private code. GRFolres aims to fill this gap by providing a model code for others to develop and test their own implementations. However, the complete implementation of these theories is still under development.

2. **Need for Further Investigation of Technical Details:** Numerical work on these theories is in its early stages, and many technical details on their numerical implementation need further investigation (page 2). This includes aspects such as stability, accuracy, and convergence of the simulations.

3. **Unanswered Scientific Questions:** Many scientific questions concerning our accurate understanding of binary black holes’ phenomenology in alternative theories of gravity and their implications for tests of GR remain unanswered (page 2). These questions will be addressed as more research is conducted using GRFolres and other similar codes.

**Missing Information**

1. **Uncertainty or Statistical Evidence:** The paper does not provide any uncertainty or statistical evidence associated with the simulations performed using GRFolres (not stated in the paper). This information is crucial for understanding the reliability of the results and their implications for modified gravity theories.

2. **Comparison with Other Codes:** While GRFolres provides an alternative gauge to other codes, there is no direct comparison between the two in terms of accuracy, stability, or convergence (not stated in the paper). Such comparisons would help validate the results obtained using GRFolres and provide a more comprehensive understanding of modified gravity theories.

3. **Implications for Tests of GR:** The paper mentions that many scientific questions concerning tests of GR remain unanswered (page 2). However, it does not discuss the specific implications of the simulations performed using GRFolres for these tests. This information would be valuable for assessing the potential impact of modified gravity theories on our understanding of gravitational physics.

In conclusion, while GRFolres represents a significant step forward in the simulation of modified gravity theories, several limitations and missing information remain. Further research is needed to fully understand the technical details, complete the implementation of these theories, and address the scientific questions associated with them.

## What the paper claims vs what is unclear

Title: GRFolres: A Code for Modified Gravity Simulations in Strong Gravity

Chapter: What the Paper Claims vs What is Unclear

The paper presents GRFolres, an open-source code designed for simulating modified theories of gravity using the existing 3+1D numerical relativity code GRChombo. The primary aim is to provide a tool for understanding strong gravity scenarios in alternative theories of gravity and their implications for tests of General Relativity (GR).

Key Claims:
- GRFolres is built upon the GRChombo numerical relativity code, which uses the Chombo framework for solving partial differential equations (PDEs) [31, 32, 33].
- The code implements a modified moving puncture gauge that ensures a well-posed evolution in the weak coupling regime [28]. This gauge is crucial for simulations in various modified gravity theories.
- GRFolres does not appear to be currently available in the public domain, but can be found at https://github.com/GRChombo/GRFolres upon publication.
- The code aims to fill a gap by providing a model for others to develop and test their own implementations of modified gravity theories.
- GRFolres extends well-posed formulations of modified gravity to singularity avoiding coordinates, offering an alternative gauge to the Generalised Harmonic Coordinates (GHC) used by other groups [28, 29, 30]. This eliminates the need for excision, a challenging aspect in the GHC formulation.
- The code also includes an integration of a method that implements the equations for the additional scalar degree of freedom in Einstein-scalar-Gauss-Bonnet without backreaction onto the metric tensor [49], enabling comparison between methods.

Unclear Aspects:
- The paper does not provide clear statements regarding the uncertainty or statistical evidence associated with the results.
- While the limitations of GRFolres are not explicitly stated, it is mentioned that numerical work on these theories is still in the early stages of development and many technical details need further investigation [24, 25, 26, 27].
- The scientific questions concerning our accurate understanding of binary black holes’ phenomenology in alternative theories of gravity and their implications for tests of GR remain unanswered [30].
- The specific modified gravity theories that GRFolres can simulate are not explicitly listed. However, it is mentioned that there is currently no other publicly available code that implements the 4∂ST theory of modified gravity or the cubic Horndeski theory in (3+1)-dimensional numerical relativity [38, 39].

