# 📊 Nanofluid Heat Transfer Dashboard

## 🚀 Overview

This project is an interactive data visualization dashboard built using Streamlit and Plotly to explore how nanofluid parameters influence heat transfer performance.

It allows users to:

* Filter experimental data by nanoparticle type and base fluid
* Visualize relationships between temperature and heat transfer coefficient
* Compare average performance across nanoparticle types
* Inspect detailed data points interactively

---

## 📁 Dataset

The dataset used:

* `nanofluid_heat_transfer_dataset.csv`

### Key Features:

* Temperature (°C)
* Flow Velocity (m/s)
* Volume (%)
* Nanoparticle_Type
* Base_Fluid
* Heat Transfer Coefficient (W/m²K)

---

## 🛠️ Tech Stack

* Python
* Streamlit
* Pandas
* Plotly Express

---

## 🎛️ Features

### 1. Sidebar Filters

* Select Nanoparticle Type
* Select Base Fluid

These filters dynamically update all visualizations in the dashboard.

---

### 2. Scatter Plot

* X-axis: Temperature
* Y-axis: Heat Transfer Coefficient
* Interactive point selection

Clicking a point reveals full parameter details for that configuration.

---

### 3. Comparative Bar Chart

* Displays average heat transfer coefficient
* Grouped by nanoparticle type
* Filtered by selected base fluid

---

### 4. Data Table and Best Configuration

* Displays filtered dataset
* Identifies the configuration with the highest heat transfer coefficient

---

## 🧠 Insights

* Compare performance of nanoparticles in different base fluids
* Understand the effect of temperature on heat transfer
* Identify optimal configurations for maximum efficiency

---

## 🔧 Future Improvements

* Add machine learning model for prediction
* Implement optimization for best parameter selection
* Add advanced visualizations (heatmaps, 3D plots)
* Deploy the application online

---

## 📌 Conclusion

This dashboard provides a foundation for exploring nanofluid heat transfer data. It can be extended into a predictive and optimization tool for real-world applications.



## How to Run

```bash
pip install -r requirements.txt
streamlit run app.py
