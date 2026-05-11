# UHECR-Predictive-Automation
Predictive automation architecture for complex energy systems. Applies advanced signal processing and Machine Learning to detect and predict extreme energy fluctuations in real-time.
# Project: Artificial Intelligence Architecture for Non-Linear High-Energy Signal Analysis

**Author:** Nelson Steven Osorio Rincon 
**Profile:** Electromechanical Engineer | AI Solar & Automation Specialist  
**Data Source:** Pierre Auger Observatory (Cosmic Ray Dataset)

---

## 1. Executive Summary
This project documents the development of an end-to-end data pipeline designed to detect, filter, and predict extreme energy events. Using real subatomic particle impact data, fractal analysis techniques (Hurst Exponent) and supervised machine learning (Random Forest) were implemented to decipher patterns in seemingly chaotic time series. This framework is directly transferable to predicting power grid failures, inverter clipping, and optimizing large-scale solar photovoltaic (PV) arrays.

## 2. Phase I: Data Ingestion and Software Architecture
The initial challenge involved connecting to a massive raw database in CSV format.
* **Technical Milestone:** Implementation of a dynamic data loader in Python using Pandas.
* **Challenge Overcome:** Programmed logic to automatically identify Energy, GPS Time, and Zenith Angle columns, bypassing static hardcoding.

## 3. Phase III: Time-Frequency Analysis (Continuous Wavelet Transform)
To visualize the non-linear nature of the signal, a Continuous Wavelet Transform (CWT) was applied. This allowed for the identification of energy bursts across different scales and time intervals.

<img width="1536" height="754" alt="Figure_1" src="https://github.com/user-attachments/assets/520eb986-a522-4f71-8b68-65edd969d9f0" />

* **Observation:** The resulting scalogram reveals "Fractal Resonance Maps." The bright vertical structures indicate synchronized high-energy arrivals, which are distinct from Gaussian white noise.
* **Significance:** This step confirms that the data contains structured information, justifying the use of advanced predictive models.

## 4. Phase IV: Fractal Memory and Non-Linearity Analysis (Hurst Exponent)
Once the signal structure was confirmed via Wavelet analysis, the Rescaled Range (R/S) algorithm was used to quantify the long-term memory of the series.

<img width="1000" height="600" alt="Figure_5" src="https://github.com/user-attachments/assets/ee20506f-cbc7-42f1-8b33-2edc2cc8eb7f" />

* **Critical Discovery:** Calculated a Hurst Exponent of **H = 0.2988**. 
* **Interpretation:** A value of H < 0.5 demonstrates an anti-persistent series (mean reversion). This means the system has an inherent "balancing" mechanism where extreme energy spikes are typically followed by corrective lower-energy events.

## 5. Phase V: Predictive Modeling via Machine Learning
The final stage involved training a **Random Forest Regressor** to predict the magnitude of the next energy pulse.
* **Features:** Lagged variables (T-1, T-2, T-3) were used to capture the temporal dependency identified in Phase IV.
* **Outcome:** The model successfully adapts to the mean-reverting nature of the signal, providing proactive energy forecasts.

## 6. Phase VI: Industry Transferability (Solar & Automation)
This architecture is a direct template for utility-scale solar energy management:
1.  **Irradiance Forecasting:** Using Wavelet analysis to detect cloud-induced ramp events in PV plants.
2.  **Predictive Maintenance:** Applying Hurst Exponents to identify "memory" in inverter thermal cycles before a failure occurs.
3.  **Smart Tracking:** Automating electromechanical solar trackers based on real-time predictive data to maximize performance during volatile weather.

**Application in the Renewable Sector:** The exact same Python architecture and predictive logic used here to forecast intergalactic energy bursts is directly applicable to the solar industry. This algorithm can be deployed to predict voltage drops in PV arrays, forecast weather-induced irradiance fluctuations, and automate the positioning of electromechanical solar trackers proactively, maximizing the ROI of utility-scale energy projects.
