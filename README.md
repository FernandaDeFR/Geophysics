# Geophysics Data Science Research Project

## Project Overview

This project represents a focused effort to expand my technical expertise in **Geophysics Data Science**. Building upon previous work related to **Geoneutrinos** and Earth structure modeling, this initiative explores advanced computational methods for analyzing subsurface properties.

The knowledge gained from these stages is directly applicable to complex inverse problems, lithology classification, and seismic interpretation, areas of high professional interest for my future specialization.

## Project Structure and Progress

The repository is structured by distinct stages, each tackling a specific geophysics problem using a different ML framework.

### Phase 0: Initial Geophysical Model (Visualization)

* **File:** `geophysics.py`
* **Description:** This script establishes the foundational principle of the project: the **layered structure of the Earth** and the distinct relationship between **Depth**, **P-wave Velocity (Vp)**, and **Density ($\rho$)**. This initial visualization provides context for the properties that the subsequent ML models attempt to classify or invert.

### Phase 1: Lithology Classification using Scikit-learn

* **Files:** `data_generation.py`, `classification_analysis.ipynb`
* **Objective:** To build a robust supervised classification model that automatically predicts the **rock type (Lithology)** from simulated physical property measurements (Vp, Density, Porosity). This is a practical application of data classification common in well-log analysis.
* **ML Focus:** Data preparation, Feature Scaling, Training a Classification Model (e.g., Random Forest or SVM), and rigorous performance evaluation using **Scikit-learn**.

### Phase 2: Geophysical Inversion using PyTorch

* **Objective:** To develop and train a simple Artificial Neural Network (ANN) using **PyTorch** to solve a simplified **inverse problem**. This typically involves estimating subsurface parameters (like layer thickness or velocity) from surface measurements.

### Phase 3: Subsurface Boundary Segmentation using TensorFlow/Keras

* **Objective:** Implement a Convolutional Neural Network (CNN) architecture with **TensorFlow/Keras** for semantic segmentation on synthetic geophysical images (e.g., delineating layer boundaries or structural features on seismic profiles).

## Phase 1: Simulated Data Basis

The data for the classification stage is synthetic and generated to simulate the physical contrast between common sedimentary rock types.

### Model Parameters

The data is created using a **Normal (Gaussian) distribution** for each rock type. The means ($\mu$) and standard deviations ($\sigma$) were chosen based on typical ranges found in the academic literature to ensure geological plausibility and effective separability for the ML algorithm.

| Rock Type | Vp $\mu$ (km/s) | $\rho$ $\mu$ (g/cm³) | $\phi$ $\mu$ (frac.) |
| :--- | :--- | :--- | :--- |
| **Sandstone** | 4.5 | 2.2 | 0.25 |
| **Shale** | 5.2 | 2.5 | 0.10 |
| **Limestone** | 6.0 | 2.8 | 0.05 |

## Supporting Literature

The physical property relationships modeled in this project are based on established principles in petrophysics and rock physics.

* **Mavko, G., Mukerji, T., & Dvorkin, J.** (2020). *The Rock Physics Handbook: A Guide to the Physical Properties of Rocks*. Cambridge University Press.
* **Tiab, D., & Donaldson, E. C.** (2015). *Petrophysics: Theory and Practice of Measuring Reservoir Rock and Fluid Transport Properties*. Elsevier.

## Prerequisites

To run and replicate the analyses in this repository, the following Python dependencies are required:

```bash
pip install numpy pandas matplotlib scikit-learn
# Future dependencies for phases 2 and 3 will include torch and tensorflow