# Measuring Regolith Strength in Reduced Gravity Environments in the Laboratory

Mode: expert

## Assistant summary
Development of a device to measure regolith material properties under reduced gravity, useful for planetary exploration missions.

## Problem
Lack of understanding about the behavior of regolith materials under low-gravity conditions for space exploration missions.

## Method
Design and development of a Shear and Compression Cell (SCC) for measuring mechanical properties of granular materials in reduced gravity environments, tested using a drop tower that can simulate the gravitational environments of celestial bodies.

## Key results
The SCC can measure Young's modulus, angle of internal friction, bulk cohesion, and tensile strength under both reduced and microgravity conditions.

## Limitations
Limitations not stated clearly in the provided abstract

## Missing info
- Baselines or comparisons are missing
- Uncertainty or statistical evidence is missing
- Limitations are not stated clearly
- Code or reproducibility details are missing

## Executive scientist summary
Executive Scientist Summary

Title: Measuring Regolith Strength in Reduced Gravity Environments in the Laboratory

1. Overview

The paper presents the development of a Shear and Compression Cell (SCC) designed to measure the mechanical properties of granular materials under reduced gravity conditions, which is crucial for planetary exploration missions. The SCC consists of shear and compression actuators, load cells, and an inertial measurement unit (IMU).

2. Methodology

The SCC's methodology involves two main steps: shear measurement and calibration. In the shear measurement process, a specific normal force is applied to the sample, and then the shear actuator shears it. The resulting shear stress-time profile is analyzed to identify the sample yield point, which allows for the extraction of key mechanical properties such as Young's modulus, angle of internal friction, bulk cohesion, and tensile strength (pages 1-3).

During calibration, the load cell's accuracy is verified using mass standards, and linear corrections can be applied if necessary. The actuator travel sensors are also checked for accuracy using a micrometer (page 4).

3. Shear Yield Identification

Two methods are employed to identify the shear yield: an automated method using the second derivative of the slope and a manual method via user input (page 5). The identified yield points are stored in a spreadsheet along with the normal force applied, which is then used to produce a cumulative "Shear Yield vs Normal Force" scatter plot. This allows for the extraction of material properties using linear regression (page 5).

4. Drop Tower Configurations

The paper describes two drop tower configurations: micro- and reduced gravity measurements. The reduced gravity setup is designed to simulate the gravitational environment of celestial bodies like Titan and includes an electromagnet for controlling the test cell drop under software command (pages 5-7).

5. Limitations and Future Improvements

While the paper presents a valuable tool for understanding regolith materials, it does not provide information on baselines or comparisons, uncertainty, or statistical evidence (missing signals). The limitations of the SCC are not stated clearly, and code or reproducibility details are missing. Potential future improvements include increasing the speed of the actuators to enable using shorter drop towers and miniaturizing the electronics/battery for easier cryogenic cooling (page 7).

6. Conflict of Interest, Acknowledgments, and Data Availability

The authors have no conflicts to disclose. This work acknowledges funding from the NSF AAG grant 1830609 and NASA CDAP grant 80NSSC21K0528 (pages 7-1). The data that supports the findings in this paper is available from the authors upon reasonable request (page 9).

In conclusion, the SCC presented in this paper provides a significant contribution to the field of planetary exploration by enabling the measurement of regolith material properties under reduced gravity. Further research could address the missing signals and limitations to enhance the accuracy and applicability of the device.

## Problem framing and novelty
**Chapter: Problem Framing and Novelty**

**1. Problem Statement**

The primary objective of this research is to develop a Shear and Compression Cell (SCC) capable of measuring the mechanical properties of granular materials under reduced gravity environments, which is crucial for understanding planetary surfaces and advancing space exploration missions. The SCC will be designed to measure key parameters such as Young's modulus, angle of internal friction, bulk cohesion, and tensile strength in various celestial bodies like the Moon, Titan, and small rubble pile asteroids.

**2. Novelty and Significance**

The proposed SCC offers a unique solution to the challenges associated with measuring regolith properties in reduced gravity environments. By utilizing a drop tower with interchangeable configurations, we can simulate gravitational conditions of various celestial bodies, providing valuable insights into the behavior of regolith materials and their implications for future space exploration missions.

**3. Baseline and Comparison**

The paper does not provide explicit baselines or comparisons to other existing methods for measuring regolith properties in reduced gravity environments. However, it mentions that this research aims to study granular material strength in acceleration environments relevant to various planetary bodies, which suggests a need for more precise and versatile equipment than current methods.

**4. Uncertainty and Statistical Evidence**

The paper does not present any statistical evidence or uncertainty analysis related to the SCC's measurements. Future work could involve conducting comprehensive studies to establish the accuracy, precision, and repeatability of the SCC's results.

**5. Limitations**

While the paper discusses the design and functionality of the SCC, it does not clearly state the limitations of the device, such as the maximum sample size, material types compatible with the cell, or the minimum and maximum gravitational environments it can simulate.

**6. Code and Reproducibility**

The paper mentions a script used for producing scatter plots and extracting material properties but does not provide details about the code or make it publicly available for reproducibility purposes. future work could involve making the code open-source to allow researchers to validate and build upon the SCC's methodology.

**7. Future Improvements**

The paper discusses potential improvements, such as increasing the speed of compression and shear actuators, miniaturizing electronics and batteries, and facilitating cryogenic cooling without damaging components. These enhancements could further refine the SCC's performance and expand its capabilities in planetary exploration research.

**8. Conflict of Interest, Authors' Contributions, Data Availability, Acknowledgements, and References**

The paper includes a conflict of interest statement, authors' contributions, data availability statement, acknowledgments, and references sections, providing transparent information about the study's funding sources, collaborators, and ethical considerations.

## Method details and why it works
**Chapter: Method Details and Why It Works**

**1. Device Overview**

The report presents the design and development of a Shear and Compression Cell (SCC) for measuring the mechanical properties of regolith materials under reduced gravity environments. The SCC is crucial for planetary exploration missions involving surface interactions, such as those to asteroids and moons [PAGE 1].

**2. Key Measurements**

The SCC allows for the following measurements:
- Young's modulus of the material.
- Angle of internal friction (AIF).
- Bulk cohesion.
- Tensile strength.

These measurements are significant as they allow the study of various granular phenomena in celestial bodies [PAGE 2].

**3. Shear Yield Identification and Data Visualization**

For shear yield identification, two methods are employed:

a) Automated Method: The first method uses the second derivative of the slope to find the point with the most negative rate of change, but it may not always accurately identify the location of the sample yield on the shear stress-time curve. After each attempt, the shear stress-time curve is shown to the user for verification [PAGE 5].

b) Manual Method: In cases where the automated method fails, a manual method provides a way for the user to interactively select the yield point on the graph of the shear stress-time profile [PAGE 5].

**4. Calibration**

During installation of the SCC onto the drop tower, load cell calibration is verified using mass standards to apply a static load to both the compression and shear sensors. If required, a linear correction can be applied (slope and offset) to refine the load cell calibration accuracy [PAGE 4].

**5. Drop Tower Configurations**

The paper discusses two drop tower configurations: microgravity and reduced gravity setups. The reduced gravity setup is designed to simulate the gravitational environments of celestial bodies like the Moon and Titan [PAGE 7].

**6. Conflict of Interest, Authors Contributions, Data Availability, Acknowledgments, and References**

The report includes sections on conflict of interest, authors' contributions, data availability, acknowledgments, and references, which are not detailed here due to the focus on method details and why they work [PAGE 9-10].

**Why It Works**

By combining a Shear and Compression Cell with a drop tower, researchers can study regolith material properties under reduced gravity conditions relevant to various planetary bodies. The SCC's design allows for the measurement of key mechanical properties, which will aid in understanding regolith behavior and its implications for future space exploration missions. [PAGE 1]

## Results, evidence strength, and uncertainty
Chapter: Results, Evidence Strength, and Uncertainty

Results and Evidence Strength

The Shear and Compression Cell (SCC) was designed to measure the mechanical properties of regolith materials under both reduced gravity and microgravity conditions. The SCC is capable of determining key parameters such as Young's modulus, angle of internal friction, bulk cohesion, and tensile strength.

The shear yield identification method employed by the SCC involves two approaches: an automated method using the second derivative of the slope to find the point with the most negative rate of change, and a manual method where the user can interactively select the yield point (Figure 7). The identified yield points are stored in a spreadsheet along with the normal force applied. A separate script is used to produce a cumulative "Shear Yield vs Normal Force" scatter plot, allowing for the extraction of material properties through linear regression fitting.

The SCC's load cell calibration is verified using mass standards to apply a static load to both the compression and shear sensors. If necessary, a linear correction can be applied (slope and offset) to improve the load cell calibration accuracy. The actuator travel sensors are also checked using a micrometer to ensure the accuracy of the displacement data.

The drop tower configurations designed for micro- and reduced gravity measurements include a telescopic microgravity setup and a 1.8m high reduced gravity setup, which went through design iterations using counterweight and breaking motor ([PAGE 7]). The reduced gravity tower is equipped with an electromagnet to hold the counterweight and electronically release the test cell drop under software control.

Uncertainty and Limitations

The paper does not provide specific details regarding the uncertainty or statistical evidence associated with the SCC's measurements. Also, there are no baselines or comparisons presented in the study to provide a context for the obtained results. The limitations of the SCC, such as the time required for a measurement cycle and material leakage during shear measurements, are mentioned but not quantified.

Code and reproducibility details are also missing from the paper, making it challenging for others to reproduce the experiments or further analyze the data.

Conflict of Interest Statement, Author Contributions, Data Availability Statement, Acknowledgments, and References are included in the paper ([PAGE 1-X]).

## Comparisons, baselines, and what is better here
Comparisons, Baselines, and What is Better Here

In this section, we will discuss comparisons, baselines, and what is better in terms of the development of the Shear and Compression Cell (SCC) for measuring regolith material properties under reduced gravity.

Comparisons:
The SCC presented in this paper does not seem to have direct comparisons with existing equipment or techniques for measuring regolith strength in reduced gravity environments. However, it is important to note that the SCC aims to provide a valuable tool for understanding the behavior of regolith materials and their implications for future space exploration missions (Page 1).

Baselines:
No baseline measurements are presented in the paper. The development and testing of the SCC focus on its design, functionality, and capabilities, but no specific baseline data is provided for comparison purposes.

What is Better:
The SCC provides a unique and versatile solution for measuring key mechanical properties of granular materials under both reduced gravity and microgravity conditions. The cell's ability to detect material yield in shear and compression, as well as its compatibility with various drop tower configurations, makes it an essential tool for studying granular phenomena in the solar system (Pages 1-2).

The SCC design has several advantageous features, including:

1. Load cells installed in floating mounts to preclude load paths that are not in the shear or compression planes.
2. Low friction bearings between upper and lower shear boxes to help mitigate leakage of regolith during compression/shear events.
3. Adjustable spacing between the upper and lower shear boxes, removable top and bottom for material loading and unloading, and compatibility with various drop tower configurations (Page 3).
4. A high-speed microcontroller that orchestrates various input/output parameters, processes all sensor data at 50 samples per second, and streams data over a wireless 2.4 GHz Bluetooth link (Page 3).
5. The ability to study granular material strength in acceleration environments relevant to the surfaces of various planetary bodies in the solar system (Page 7).

However, it should be noted that there are some limitations and missing details:
- Uncertainty or statistical evidence is not presented in the paper.
- Limitations and potential errors associated with the use of the second derivative method for shear yield identification are not discussed.
- The paper does not provide information on the reproducibility of results or the possibility of inter-laboratory comparisons.
- There is no discussion of potential sources of error or potential improvements to the SCC design.

In conclusion, the SCC presented in this paper offers a significant advancement in measuring regolith material properties under reduced gravity. While some limitations and missing details are present, the cell's versatility and unique features make it an essential tool for future space exploration missions. Further research is needed to address potential sources of error, improve the accuracy of results, and establish baselines for comparison purposes.

## Limitations, risks, and failure modes
Chapter: Limitations, Risks, and Failure Modes

In this chapter, we will discuss the limitations, risks, and potential failure modes associated with the device presented in "Measuring Regolith Strength in Reduced Gravity Environments in the Laboratory."

1. Baselines or Comparisons:
The paper does not provide any baselines or comparisons for the results obtained using the Shear and Compression Cell (SCC). This makes it difficult to assess the accuracy and reliability of the device, as there is no context for interpreting the data collected. [PAGE 1]

2. Uncertainty or Statistical Evidence:
The paper does not provide any information about the uncertainty associated with the measurements or statistical evidence supporting the results. This lack of information makes it challenging to evaluate the precision and confidence in the data obtained. [PAGE 1, 5]

3. Limitations:
Several limitations are discussed throughout the paper. These include:
   a. Automated shear yield identification method not always accurately identifying the location of the sample yield on the shear stress-time curve ([PAGE 5]).
   b. The need for manual intervention when the automated method fails to accurately detect the yield point ([PAGE 5]).
   c. The inability to use the IMU's accelerometer to sense when a fall is initiated, as it does not allow enough time for the sample to have a complete shear within the height of the micrograv-ity tower ([PAGE 4]).
   d. The potential need for future improvements, such as increasing the speed of the compression and shear actuators, further miniaturization of electronics/battery, and facilitating cryogenic cool down of the SCC without potential damage to the lithium battery or stressing commercial electronic components ([PAGE 7]). [PAGE 4, 5, 7]

4. Code or Reproducibility:
The paper does not provide any details about the code used in the SCC or how it can be reproduced by others. This makes it difficult for others to validate the results or build upon the work presented. [PAGE 3, 5]

5. Risks and Failure Modes:
Potential risks and failure modes associated with the device include:
   a. Inaccurate or inconsistent data due to issues with the automated shear yield identification method or the need for manual intervention ([PAGE 5]).
   b. Limited applicability, as the device may not be suitable for certain types of regolith materials or gravitational environments (not stated in the paper).
   c. Potential damage to the lithium battery or stressing commercial electronic components during cryogenic cool down or when subjected to extreme temperatures or conditions ([PAGE 7]).
   d. Dependence on external factors, such as the drop tower and vacuum chamber configurations, which may not always be available or optimal for specific experiments (not stated in the paper). [PAGE 4, 5, 7]

In conclusion, while the Shear and Compression Cell (SCC) presents a valuable tool for measuring the mechanical properties of granular materials in low-gravity environments, several limitations and potential risks exist. Future work should aim to address these issues, such as providing baselines or comparisons, addressing uncertainty, improving automation, ensuring code reproducibility, and minimizing risks during operation and maintenance.

## What becomes possible now
Chapter: What Becomes Possible Now

With the development of the Shear and Compression Cell (SCC) for measuring regolith material properties under reduced gravity, significant advancements are now possible in the field of planetary exploration. The SCC, described in detail in Measuring Regolith Strength in Reduced Gravity Environments in the Laboratory, offers a valuable tool for understanding the behavior of granular materials, particularly regolith, under various planetary conditions.

1. Understanding Material Properties in Low-Gravity Environments:
The SCC is designed to measure key mechanical properties such as Young's modulus, angle of internal friction, bulk cohesion, and tensile strength under reduced gravity. This capability enables the study of granular material strength in acceleration environments relevant to various planetary bodies like the Moon, Titan, and small rubble pile asteroids such as Ryugu and Bennu.

2. Simulating Gravitational Environments:
By utilizing a drop tower with interchangeable configurations, we can simulate the gravitational environments of celestial bodies. The paper describes both microgravity and reduced gravity tower configurations. The reduced gravity tower was initially designed based on a classic Atwood machine with a counterweight, but later iterations included a breaking motor to achieve the desired acceleration environment.

3. Automated and Manual Shear Yield Identification:
For shear yield identification, two methods are employed in the SCC. The first method is automated, attempting to use the second derivative of the slope to find the point with the most negative rate of change. However, this method does not always accurately identify the location of the sample yield on the shear stress-time curve. In such cases, a manual method allows for user input to select the yield point interactively on the graph (Figure 7).

4. Calibration and Data Collection:
The SCC's load cell calibration is verified using mass standards that apply a static load to both compression and shear sensors during installation onto the drop tower. A linear correction can be applied if necessary, saving the parameters in the controller's non-volatile memory. The IMU is used to sense when a drop is triggered, and all data is wirelessly transferred to the acquisition computer once the drop routine is complete.

5. Future Improvements:
Potential future improvements for the SCC include increasing the speed of the compression and shear actuators to enable using shorter drop towers and further miniaturization of the electronics/battery into an assembly that could be easily removed without damaging the lithium battery or stressing commercial electronic components.

In conclusion, the SCC presents a significant step forward in our ability to measure and understand regolith material properties under reduced gravity conditions. This research is crucial for advancing planetary exploration missions involving surface interactions on asteroids and moons. The SCC, coupled with the drop tower, offers a valuable tool for understanding the behavior of regolith materials and their implications for future space exploration missions.

It should be noted that while the paper provides detailed information about the design, development, and operation of the SCC, it does not provide baselines or comparisons, uncertainty or statistical evidence, limitations, code or reproducibility details. These aspects could potentially be addressed in future research to further refine and validate the SCC's capabilities.

## Next experiments and near term upgrades
Chapter: Next Experiments and Near Term Upgrades

The proposed experiments and upgrades for the Shear and Compression Cell (SCC) aim to improve its functionality, efficiency, and applicability in measuring regolith material properties under reduced gravity.

1. Improving Automated Yield Detection

To enhance the accuracy of identifying the sample yield point during shear stress-time curve analysis, it is necessary to refine the automated method for yield identification. The current method employs the second derivative of the slope, but it occasionally fails to accurately locate the yield point (Page 5). To address this issue, a more robust algorithm can be developed that utilizes machine learning techniques or other advanced methods to improve the accuracy and consistency of yield detection.

2. Uncertainty and Statistical Evidence Analysis

To provide a more comprehensive understanding of the regolith material properties, it is essential to include uncertainty analysis and statistical evidence in the experimental results. This will help determine the reliability and precision of the obtained data and facilitate comparison with previous studies or other experiments. Incorporating error propagation calculations, confidence intervals, and hypothesis testing can ensure a more robust and trustworthy interpretation of the findings (Not stated in the paper).

3. Calibration and Sensor Improvements

The load cell calibration process ensures accurate force measurements during experiments. However, it would be beneficial to implement an auto-calibration feature that can continuously monitor and adjust the calibration parameters as needed, thereby reducing human intervention and improving data quality (Page 4). Additionally, exploring alternative load cells with improved accuracy, resolution, and temperature stability can further enhance the SCC's performance.

4. Enhanced Drop Tower Configurations

The drop tower configurations are designed to simulate various gravitational environments. To expand the range of simulated acceleration environments, it is suggested to investigate additional designs for the reduced gravity tower, such as using different materials or employing motor-based breaking systems (Page 7). Additionally, optimizing the speed of the compression and shear actuators can enable the use of shorter drop towers and facilitate miniaturization efforts.

5. Reproducibility and Code Sharing

To promote transparency and reproducibility in the research process, it is essential to make the experimental setup, code, data, and analysis methods publicly available. This will allow other researchers to verify and build upon the findings presented in this paper (Not stated in the paper).

6. Future Improvements and Collaborations

Future improvements can be made by collaborating with experts in various fields, such as materials science, aerospace engineering, and planetary science. These collaborations will lead to innovative solutions that address current limitations and enable further advancements in measuring regolith material properties under reduced gravity (Page 1).

7. Conflict of Interest Statement, Authors Contributions, Data Availability, Acknowledgments, and Funding

To ensure the integrity of the research, it is essential to disclose any potential conflicts of interest. The authors have no conflicts to disclose as stated in the paper (Page 9). Citing the contributions of each author, making data available upon reasonable request, acknowledging funding sources, and thanking collaborators are also important steps in maintaining academic integrity and transparency (Pages 8-9).

In summary, the next experiments and near term upgrades for the SCC involve improving automated yield detection, analyzing uncertainty and statistical evidence, calibrating sensors, enhancing drop tower configurations, promoting reproducibility, and collaborating with experts. These improvements will enable more accurate measurements of regolith material properties under reduced gravity, contributing to a better understanding of planetary surfaces for future space exploration missions.
