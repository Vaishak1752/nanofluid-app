# Interactive Nanofluid Heat Transfer Dashboard

## Overview
This project presents an interactive dashboard for analyzing nanofluid heat transfer performance. It enables users to explore how temperature, flow velocity, nanoparticle concentration, and material type influence thermal efficiency.

---

## Problem
Engineering datasets related to thermal systems are often complex and difficult to interpret. Extracting meaningful insights for decision-making requires interactive exploration rather than static analysis.

---

## Solution
This project provides an interactive dashboard built using Streamlit and Plotly that allows users to:

- Adjust system parameters dynamically  
- Visualize thermal performance trends  
- Compare nanoparticle materials  
- Identify optimal configurations  

---

## Features

- 🔧 **Interactive Controls**
  - Temperature (°C)
  - Flow Velocity (m/s)
  - Volume Fraction (%)
  - Nanoparticle Type

- 📊 **Visualization**
  - Scatter plot: Temperature vs Heat Transfer Coefficient  
  - Color-coded by nanoparticle type  

- ⚖️ **Material Comparison**
  - Average heat transfer coefficient across nanoparticle types  

- 🧠 **Decision Support**
  - Filters dataset based on selected parameters  
  - Identifies best configuration based on heat transfer coefficient  

- 📋 **Dynamic Data Display**
  - Shows filtered dataset  
  - Displays number of matching results  

---

## Tech Stack

- Python  
- Streamlit  
- Plotly  
- Pandas  

---

## Dashboard Preview

- <img width="1280" height="710" alt="dashboard" src="https://github.com/user-attachments/assets/5cf4b405-c33f-4d97-9581-17ff7341bcd1" />


## How to Run

```bash
pip install -r requirements.txt
streamlit run app.py
