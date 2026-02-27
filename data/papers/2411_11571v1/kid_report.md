# Measuring Regolith Strength in Reduced Gravity Environments in the Laboratory

Mode: kid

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

## What this paper is about
Title: Measuring Regolith Strength in Reduced Gravity Environments in the Laboratory

Chapter: Overview of the Paper

Summary Baseline:
The paper discusses the design and development of a Shear and Compression Cell (SCC) for measuring regolith material properties under reduced gravity conditions, crucial for understanding planetary exploration missions involving surface interactions.

Key Findings & Limitations:
- The SCC is designed to measure key mechanical properties like Young's modulus, angle of internal friction, bulk cohesion, and tensile strength in low-gravity environments.
- By utilizing a drop tower with interchangeable configurations, the research simulates the gravitational environments of celestial bodies such as the Moon and Titan.
- The SCC consists of a shear actuator, compression actuator, upper and lower shear boxes, a load cell system, and an electronics unit for data collection and analysis.
- The device is compatible with several drop tower configurations to cater to various gravitational scenarios.
- Uncertainty or statistical evidence is not explicitly mentioned in the paper. Similarly, baselines or comparisons are not provided, and limitations are only vaguely stated.
- Code or reproducibility details are absent from the paper.

Introduction:
Five decades of solar system exploration have shown that most planetary surfaces are covered with granular materials called regolith. Interacting with these regolith materials is challenging, and understanding their mechanical properties in low-gravity environments is vital for future space exploration missions. This research aims to address this need by presenting the SCC design for measuring key mechanical properties of granular materials under both reduced gravity and microgravity conditions.

Methodology:
The paper discusses the conceptualization, design, and development of the Shear and Compression Cell (SCC). The device consists of a shear actuator, compression actuator, upper and lower shear boxes, a load cell system, and an electronics unit. The SCC is mounted onto various drop tower configurations to simulate the gravitational environments of celestial bodies such as the Moon and Titan.

Key Measurements:
The primary measurements of interest are shear stress over time (displaying the shear yield of the sample) and associated compressive strain, which help in understanding granular material strength under reduced gravity conditions.

Calibration & Data Analysis:
During installation, the SCC's load cell calibration is verified using mass standards to apply a static load to both the compression and shear sensors. If necessary, linear corrections can be applied for improved load cell calibration accuracy. The actuator travel sensors are also checked using a micrometer to validate the displacement data. Data analysis includes identifying the material yield point through two methods: automated derivative-based detection and manual user input. The yield points are then used to extract key mechanical properties such as angle of internal friction, bulk cohesion, and tensile strength.

Drop Tower Configurations:
The paper describes two drop tower configurations for microgravity and reduced gravity measurements with the SCC. The microgravity setup is adjustable in height from 0.6 m to 0.9 m, while the reduced gravity setup stands at 1.8 m.

Future Improvements & Conclusion:
Ideas for future improvements include increasing the speed of the compression and shear actuators to enable using shorter drop towers and further miniaturization of the electronics/battery into an easily removable assembly. The research demonstrates that the SCC can detect material yield in both shear and compression, opening up possibilities for studying granular material strength in various planetary gravity environments.

## Big ideas you must understand first
Title: Measuring Regolith Strength in Reduced Gravity Environments in the Laboratory

Chapter: Big Ideas You Must Understand First

Overview:
This report discusses a device, called the Shear and Compression Cell (SCC), designed to measure the mechanical properties of regolith materials under reduced gravity conditions. The SCC is vital for understanding planetary exploration missions involving surface interactions on celestial bodies like the Moon and Titan. This chapter will focus on explaining the main concepts and measurements performed by the SCC.

Key Measurements:
1. Young's Modulus: By applying a force to the sample and measuring its response, we can generate a stress-strain curve. The slope of this curve provides the material's Young's modulus (Page 2).
2. Angle of Internal Friction (AIF): By applying normal stresses to the sample and measuring shear yield for various conditions, a Mohr-Coulomb diagram can be created. The linear fit's slope gives the AIF (Figure 1, Page 2).
3. Bulk Cohesion: In the Mohr-Coulomb diagram, the intersection of the linear fit with the zero normal stress axis provides the bulk cohesion of the material (Page 2).
4. Tensile Strength: The intersection of the linear fit with the zero shear yield stress axis in the Mohr-Coulomb diagram gives the tensile strength of the material (Page 2).

Shear Measurement Process:
1. User enters the desired normal force to be applied during shearing (Page 6).
2. The compression actuator applies the specified normal force, and after a brief delay, the shear actuator shears the sample. Both actuators then return to their initial position.
3. Data is exported for further analysis (Figure 8, Page 6).

SCC Design:
1. The SCC design includes load cells, shear and compression actuators, low friction bearings, adjustable spacing between upper and lower shear boxes, and a removable test cell compatible with multiple drop tower configurations (Page 3).
2. The test cell holds approximately 800 cm³ of material but can be modified to accommodate less if desired (Page 3).

SCC Controller Electronics:
1. The SCC controller is based on a high-speed microcontroller that manages input/output parameters, including actuator commands, load cells, an inertial measurement unit (IMU), and data acquisition (Figure 4, Page 3).
2. Data is streamed wirelessly to a laptop for further analysis (Page 6).

Calibration:
1. Load cell calibration is verified using mass standards during installation of the SCC onto the drop tower (Page 5).
2. Actuator travel sensors and IMU are also checked for accuracy (Page 5).

Conflict of Interest Statement, Data Availability Statement, Acknowledgments, and Contributions:
Please refer to pages 7-8 of the paper for these sections. The authors have no conflicts to disclose, the data supporting the findings is available upon reasonable request, and this work acknowledges funding from NSF AAG grant 1830609 and NASA CDAP grant 80NSSC21K0528 (Page 7).

Limitation:
The paper does not provide clear statements about the uncertainties or statistical evidence associated with the measurements, nor does it discuss the limitations of the SCC device in detail. Additionally, the code or reproducibility details are missing from the paper.

## Key terms explained simply
Chapter: Key Terms Explained Simply

1. Regolith: A type of loose, fragmental material that covers the surfaces of planets, moons, asteroids, and other celestial bodies.

2. Shear Strength: The ability of a material to resist shearing forces, which tend to cause parallel surfaces to slide relative to each other.

3. Compression Strength: The ability of a material to withstand compressive forces, which tend to decrease the volume of the material.

4. Young's Modulus (E): A measure of a material's stiffness, representing its resistance to elastic deformation when subjected to stress. It is calculated from the slope of a stress-strain curve.

5. Angle of Internal Friction (AIF): A measure of the frictional resistance between particles in a granular material, indicating how well the material can resist shear forces while being compressed.

6. Bulk Cohesion: The measure of the attractive forces between particles within a granular material that contribute to its overall strength and stability.

7. Tensile Strength: The maximum stress that a material can withstand while being pulled or stretched before breaking.

8. Drop Tower: A vertical structure used to simulate free fall conditions, enabling the study of materials under reduced gravity environments.

9. Shear and Compression Cell (SCC): A device designed for measuring the shear and compression strengths, Young's modulus, angle of internal friction, bulk cohesion, and tensile strength of granular materials in low-gravity environments. The SCC consists of shear and compression actuators, upper and lower shear boxes, a load cell system, an electronics unit, and a drop tower configuration.

10. Microgravity: A condition characterized by extremely low gravity levels, typically found in space or when dropping objects from great heights.

11. Reduced Gravity: A condition simulating the gravitational environment of celestial bodies like the Moon or Titan, achieved using drop towers with specific configurations.

12. Mohr-Coulomb Diagram: A graphical representation used to analyze the strength and deformation behavior of granular materials under complex loading conditions, providing information about angle of internal friction, bulk cohesion, and tensile strength.

## What problem the authors are solving
Title: Measuring Regolith Strength in Reduced Gravity Environments in the Laboratory

Chapter: Problem Statement

Assistant summary baseline:
The authors aim to develop a device, the Shear and Compression Cell (SCC), to measure regolith material properties under reduced gravity conditions. This research is crucial for understanding planetary exploration missions involving surface interactions on celestial bodies like asteroids and moons.

Detailed Explanation:

The problem being addressed by the authors in this study revolves around the need for precise measurements of the mechanical properties of granular materials, specifically regolith, under reduced gravity conditions. This is essential for understanding and predicting the behavior of planetary surfaces during exploration missions. The primary motivation behind this research comes from the complexity of interacting with regolith materials on various planetary bodies, such as asteroids and moons, which has been identified as a key challenge in space exploration.

The authors have designed and developed an SCC to measure key mechanical properties, including Young's modulus, angle of internal friction, bulk cohesion, and tensile strength, under reduced gravity conditions (Duffey et al., 2024). By coupling the SCC with a drop tower, they can simulate gravitational environments similar to those found on the Moon and Titan. This combination provides an essential tool for studying regolith behavior and its implications for future space exploration missions.

The SCC consists of two actuators—shear and compression—and a cell containing approximately 800 cm3 of material (Figure 2). The device measures the force response of the material, producing stress-strain curves from which the Young modulus can be extracted. Additionally, by repeatedly applying a normal stress to the sample and measuring the shear yield for various normal stresses, they generate Mohr-Coulomb diagrams that help determine the angle of internal friction, bulk cohesion, and tensile strength (Figures 1 & 8).

The SCC controller electronics orchestrate various input/output parameters, including actuator commands, load cells, an inertial measurement unit, and actuator absolute positions and time (Figure 4). The system is capable of operating for up to 20 hours on a single charge, with wireless data link facilitating easy data acquisition.

While the paper presents an innovative design for measuring regolith strength under reduced gravity, it does not provide clear baselines or comparisons, uncertainty or statistical evidence, limitations, code or reproducibility details, or discuss potential conflicts of interest or acknowledgments (Duffey et al., 2024). Further research may involve optimizing the speed of actuators and miniaturizing electronics for easier cryogenic cooling.

References:
Duffey, C., Lea, M., & Brisset, J. (2024). Measuring Regolith Strength in Reduced Gravity Environments in the Laboratory. [Paper].

## How the method works step by step
Chapter: How the Method Works Step by Step

The Shear and Compression Cell (SCC) presented in the paper is designed to measure key mechanical properties of granular materials, such as regolith simulant materials, in reduced gravity environments. The device is useful for planetary exploration missions and can help understand various granular phenomena in the solar system.

**Overview of SCC Design**
[PAGE 2] Measuring Regolith Strength in Reduced Gravity Environments in the Laboratory 2

The SCC unit consists of several components:
- S- Shear Actuator
- C- Compression Actuator
- U- Upper Shear Box
- L- Lower Shear Box
- Electronics Unit (not shown)

The device is designed to measure shear and compression strengths, Young's modulus, angle of internal friction (AIF), bulk cohesion, and tensile strength.

**Young’s Modulus Measurement**
[PAGE 2] Measuring Regolith Strength in Reduced Gravity Environments in the Laboratory 2

To measure Young's modulus, a top plate is inserted into the sample, and the force response is measured. This produces a stress-strain curve that allows for the extraction of the material’s Young modulus.

**Angle of Internal Friction (AIF) Measurement**
[PAGE 2] Measuring Regolith Strength in Reduced Gravity Environments in the Laboratory 2, [PAGE 6] Measuring Regolith Strength in Reduced Gravity Environments in the Laboratory 6

To measure AIF, the cell's compression feature is used to apply a specific normal stress to the sample. By repeatedly measuring the shear yield of the sample for various normal stresses, a Mohr-Coulomb diagram can be produced, and its associated linear fit provides the material’s AIF.

**Bulk Cohesion and Tensile Strength Measurement**
[PAGE 2] Measuring Regolith Strength in Reduced Gravity Environments in the Laboratory 2

In the Mohr-Coulomb diagram, the intersection of the linear fit with the zero normal stress axis provides the bulk cohesion of the material. The intersection with the zero shear yield stress axis provides the tensile strength of the material.

**Shear Measurement Procedure**
[PAGE 6] Measuring Regolith Strength in Reduced Gravity Environments in the Laboratory 6

1. User enters the desired normal force to be applied during shearing.
2. The compression actuator applies the specified normal force to the sample, and after a brief delay, the shear actuator shears the sample.
3. Both actuators return to their initial position, and the data is exported for analysis.
4. The procedure is repeated to collect multiple data points.

**Calibration**
[PAGE 5] Measuring Regolith Strength in Reduced Gravity Environments in the Laboratory 5

During installation of the SCC onto the drop tower, the load cell calibration is verified using mass standards to apply a static load to both the compression and shear sensors. Actuator travel sensors are also checked for accuracy.

**Data Analysis**
[PAGE 6] Measuring Regolith Strength in Reduced Gravity Environments in the Laboratory 6, [PAGE 7] Measuring Regolith Strength in Reduced Gravity Environments in the Laboratory 7

The data collected during shear and compression events is analyzed to extract the key mechanical properties of the material. The analysis includes identifying the sample yield point and fitting a linear regression to the yield points to extract the angle of internal friction, bulk cohesion, and tensile strength.

**Drop Tower Configurations**
[PAGE 4] Measuring Regolith Strength in Reduced Gravity Environments in the Laboratory 4

The paper describes two drop tower configurations: microgravity and reduced gravity. The reduced gravity tower is 1.8 m high, designed to simulate acceleration environments relevant to the surfaces of various planetary bodies like the Moon, Titan, and small rubble pile asteroids.

## What results mean and why they matter
Chapter: What Results Mean and Why They Matter

Summary Baseline:
The study presents the design and development of a Shear and Compression Cell (SCC) for measuring mechanical properties of granular materials under reduced gravity environments. The SCC is used in conjunction with a drop tower to simulate gravitational environments of celestial bodies like the Moon, Titan, and small rubble pile asteroids.

Results Interpretation:
The research demonstrates the successful detection of material yield during shear and compression events in reduced gravity conditions using the SCC. The findings provide insights into granular material strength in acceleration environments relevant to various planetary bodies in the solar system.

Importance of Results:
These results are crucial for understanding the behavior of regolith materials, which will help guide future space exploration missions. Knowing the mechanical properties of these materials under different gravity conditions is essential for predicting their response during interactions with hardware and human activities on planetary surfaces.

Mechanical Properties Measurements:
- Young's modulus: The SCC measures the force response of a material, which produces a stress-strain curve from which the material's Young's modulus can be extracted (Page 2).
- Angle of internal friction (AIF): By applying a specific normal stress to the sample and measuring the shear yield for various normal stresses, a Mohr-Coulomb diagram is created. The slope of the linear fit in this diagram provides the material's AIF (Page 2).
- Bulk cohesion: In the Mohr-Coulomb diagram, the intersection of the linear fit with the zero normal stress axis provides the bulk cohesion of the material (Page 2).
- Tensile strength: The intersection of the linear fit with the zero shear yield stress axis in the Mohr-Coulomb diagram gives the tensile strength of the material (Page 2).

SCC Design Features:
- Load cells: These measure force and are installed in floating mounts, eliminating load paths outside the shear or compression planes (Page 3).
- Low friction bearing: Connecting the upper and lower shear boxes reduces leakage of regolith during compression/shear events (Page 3).
- Adjustable spacing: The distance between the upper and lower shear boxes can be altered to accommodate various sample sizes (Page 3).
- Removable material containers: The bottom and top of the shear cell are easily removable for loading, unloading, and resetting materials (Page 3).
- Compatibility with drop tower configurations: The SCC is designed to work with multiple drop tower arrangements that can simulate gravitational environments of different celestial bodies (Page 3).

SCC Controller Electronics:
The test cell controller orchestrates various input/output parameters, including shear and compression actuator commands, load cells, an inertial measurement unit (IMU), actuator absolute positions, time, and data transmission over a wireless link (Page 4). The microcontroller processes all sensor data at 50 samples per second and can operate for up to 20 hours on a single charge (Page 4).

Data Analysis:
The SCC software identifies the material yield in shear and compression, visualizes the results, and exports the data into a spreadsheet for further analysis (Page 5). Two methods are used for shear yield identification, with manual user input available if necessary (Page 5). The spreadsheet is then used to create scatter plots, enabling the extraction of the material's AIF, bulk cohesion, and tensile strength by fitting a linear regression to the yield points (Page 5).

Calibration:
During installation on the drop tower, the load cell calibration is verified using mass standards, and linear corrections can be applied if needed (Page 5). The actuator travel sensors are also checked for accuracy (Page 5).

Conflict of Interest, Data Availability, Acknowledgments, and Contributions:
The authors declare no conflicts to disclose. The data that supports the findings in this paper is available from the authors upon reasonable request (Page 7). This work acknowledges funding from NSF AAG grant 1830609 and NASA CDAP grant 80NSSC21K0528 (Page 7).

Future Improvements:
Suggestions for future improvements include increasing the speed of the compression and shear actuators, further miniaturization of electronics/battery, and cryogenic cooling without potential damage to components (Page 7).

## What could be wrong or missing
Chapter: What could be wrong or missing

The paper presents a Shear and Compression Cell (SCC) design for measuring the mechanical properties of regolith materials in reduced gravity environments. The SCC is intended for use in planetary exploration missions, such as those to asteroids and moons. While the paper provides detailed information on the design and operation of the SCC, there are several areas where more information could be beneficial.

Baselines or comparisons are missing:
The paper does not provide any baseline measurements or comparisons for the regolith simulant materials tested in the SCC. It would be useful to have a comparison with previously published data on regolith properties, or with other methods of measuring regolith strength, to validate the accuracy and reliability of the SCC.

Uncertainty or statistical evidence is missing:
The paper does not provide any information on the uncertainty or statistical significance of the measurements taken with the SCC. It would be beneficial to have an estimate of the error in the measurements, as well as statistical analysis of the data to ensure that the results are significant and repeatable.

Limitations are not stated clearly:
While the paper mentions some limitations of the SCC, such as leakage during shear measurements and the need for a large number of trials if very fine materials are used, there are other limitations that are not discussed. For example, it is not clear what range of regolith simulant materials can be tested with the SCC, or how well the SCC performs in different gravitational environments.

Code or reproducibility details are missing:
The paper does not provide any details on the code used to control the SCC or analyze the data generated by the SCC. It would be useful to have access to this code so that other researchers can reproduce the results and build upon them. Additionally, it would be helpful to have more information on how the SCC is calibrated and maintained to ensure accurate measurements.

In conclusion, while the paper presents a valuable contribution to the field of planetary exploration, there are several areas where more information could be provided to increase the confidence in the results and make the work more accessible to other researchers. Baselines or comparisons, uncertainty or statistical evidence, limitations, and code or reproducibility details are all important aspects that should be addressed in future work on this topic.

Word count: 341

## What you can do next
**Chapter: What you can do next**

**Assistant summary baseline:**
The Shear and Compression Cell (SCC) device presented in the paper allows for measuring key mechanical properties of regolith materials under reduced gravity environments, useful for planetary exploration missions. The following sections outline potential steps to further develop and utilize this technology.

**Potential enhancements and optimizations**

1. **Speeding up actuators:** To enable using shorter drop towers and potentially speed up data collection, consider increasing the speed of the compression and shear actuators. This could be achieved by updating the motor or control systems for these components.

2. **Miniaturization:** Further miniaturizing the electronics/battery assembly may help facilitate cryogenic cooling of the SCC without causing damage to the lithium battery or stressing commercial electronic components.

3. **Improving shear yield identification:** The paper mentions that there are two methods for identifying the material yield in shear, one automated and one manual. Improvements could be made to the automated method to ensure accurate detection of the sample yield on the shear stress-time curve.

4. **Data analysis script**: The script used for extracting the material's angle of internal friction, bulk cohesion, and tensile strength from the cumulative "Shear Yield vs Normal Force" scatter plot could be further optimized to improve its accuracy and efficiency.

5. **Testing on various regolith simulants:** It would be beneficial to test the SCC with different types of regolith simulants to validate its performance across a variety of materials, including those found on other celestial bodies such as Mars or asteroids like Ryugu and Bennu.

6. **Collaborations for field testing:** Collaborating with space agencies and research institutions involved in planetary exploration missions may provide opportunities to test the SCC under real-world conditions on various celestial bodies, providing valuable data about regolith materials and their implications for future space exploration missions.

**Limitations and challenges**

1. **Leakage of material during measurements:** The paper notes that there is a small amount of leakage of material during shear measurements, which could impact the accuracy of results. This may require additional testing to minimize or address this issue.

2. **Material grain size:** The rate of material leakage appears to be related to the grain size of the regolith simulant being tested. More research and potentially the development of new materials might help mitigate this issue.

3. **Operational time:** Depending on the drop tower configuration, the operational time may be limited by the duration of pumping for vacuum measurements or the reset cycle time for non-vacuum chambers. Addressing these constraints could involve improvements in the hardware and/or software to reduce the time required for each measurement or data collection cycle.

4. **Data storage and analysis:** With an increasing number of measurements, there may be a need for efficient data storage solutions and advanced data analysis techniques to manage and interpret the large amounts of data generated by the SCC.

5. **Cost and complexity:** The development and deployment of the SCC in various drop tower configurations and planetary exploration missions could involve significant costs and complexities, requiring ongoing collaboration and support from multiple organizations.

**Code and reproducibility details**

While the paper does not provide explicit code or details on how to reproduce the experiments, it does offer information about the SCC's design, measurement principles, and data analysis methods, which can serve as a foundation for others interested in building upon this research. Collaborating with the authors may also help obtain additional information necessary for reproducibility.
