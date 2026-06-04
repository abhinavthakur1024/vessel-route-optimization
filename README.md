# 🚢 Vessel Route Optimization Tool

## Overview

The Vessel Route Optimization Tool is a maritime route planning dashboard developed for the IME Innovation Challenge by TBI-GEU.

The application helps shipping operators visualize vessel routes, identify weather risk zones, estimate fuel consumption, calculate voyage duration, and compare operational costs.

---

## Features

### 🌍 Route Visualization

Displays vessel routes between Rotterdam and Singapore using waypoint data.

### ⚠ Weather Risk Detection

Highlights weather-sensitive regions that may affect voyage safety and performance.

### ⏱ ETA Estimation

Calculates Estimated Time of Arrival based on vessel speed.

### ⛽ Fuel Consumption Analysis

Estimates total fuel required for the voyage.

### 📊 Route Impact Analysis

Provides:

* Weather Delay Estimation
* Fuel Savings Analysis
* Weather Avoidance Percentage

### 💰 Cost Comparison

Compares voyage costs and estimated savings.

### ✅ Route Recommendation

Suggests safer routing decisions based on weather risk assessment.

---

## Technology Stack

* Python
* Streamlit
* Folium
* OpenStreetMap
* GitHub

---

## Project Structure

```text
route_optimization_tool
│
├── app.py
├── route_data.py
├── weather_data.py
├── calculations.py
├── requirements.txt
├── runtime.txt
│
├── data
│   └── route_waypoints.txt
│
└── assets
    └── route_sample.jpg
```

## Installation

Clone the repository:

```bash
git clone https://github.com/abhinavthakur1024/vessel-route-optimization.git
```

Move into the project folder:

```bash
cd vessel-route-optimization
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

---

## Use Case

This project demonstrates how route planning, weather awareness, and voyage analytics can be combined into a single dashboard to support maritime operations.

---

## Future Enhancements

* Live Weather API Integration
* Real-Time Vessel Tracking
* Dynamic Route Optimization
* AI-Based Route Recommendations
* Fuel Efficiency Optimization

---

## Developer

**Abhinav Thakur**

Chandigarh University

Developed for the **IME Innovation Challenge 2026**.
