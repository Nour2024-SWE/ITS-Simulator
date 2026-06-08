# 🚗 Intelligent Transportation System (ITS) Communication Simulation

### 🌐 4G vs 5G vs V2X Performance Analysis in Smart Mobility

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Simulation](https://img.shields.io/badge/Type-Network%20Simulation-green)
![OSMnx](https://img.shields.io/badge/Map%20Data-OSMnx-orange)
![Status](https://img.shields.io/badge/Status-Research%20Project-brightgreen)

---

## 📌 Overview

This project simulates a **real-world Intelligent Transportation System (ITS)** using:

* 🚘 Multiple autonomous vehicles
* 📡 Communication systems (4G, 5G, V2X)
* 🌍 Real-world map data (OpenStreetMap via OSMnx)
* ⚡ Network conditions (load + interference)

The goal is to analyze how communication technologies impact:

* Latency ⏱️
* Packet Loss 📉
* Navigation Accuracy 🧭
* Throughput 🚀

---

## 🧠 System Architecture

```mermaid
flowchart TD
A[OSMnx Real World Map] --> B[Vehicle Generator]
B --> C[Communication System Module]
C --> D[Network Conditions Simulator]
D --> E[Vehicle Mobility Simulation]
E --> F[Data Transmission Events]
F --> G[Performance Metrics Collection]
G --> H[Statistical Analysis + Visualization]
```

---

## 🚦 Simulation Workflow

```mermaid
flowchart LR
A[Select Scenario] --> B[Initialize Vehicles]
B --> C[Assign Communication Type]
C --> D[Run Mobility Simulation]
D --> E[Send Navigation Data]
E --> F[Measure Latency & Packet Loss]
F --> G[Store Metrics]
G --> H[Compare Results]
```

---

## ⚙️ Tech Stack

| Component      | Purpose                 |
| -------------- | ----------------------- |
| Python 🐍      | Core simulation engine  |
| OSMnx 🌍       | Real-world road network |
| NumPy 🔢       | Numerical computations  |
| Pandas 📊      | Data analysis           |
| Matplotlib 📈  | Visualization           |
| Time Module ⏱️ | Simulation timing       |

---

## 📡 Communication Models

The system simulates three communication technologies:

### 📶 4G

* Higher latency
* Moderate throughput
* Higher packet loss under load

### ⚡ 5G

* Ultra-low latency
* Very high throughput
* Stable performance

### 🚗 V2X (Vehicle-to-Everything)

* Balanced performance
* Optimized for smart mobility
* Adaptive communication behavior

---

## 🌐 Network Scenarios

| Factor       | Levels              |
| ------------ | ------------------- |
| Network Load | Low / Medium / High |
| Interference | None / Low / High   |

These conditions dynamically affect:

* Latency
* Packet loss
* Throughput

---

## 🚘 Vehicle Simulation Model

Each vehicle:

* Is placed on a real road network (OSMnx graph)
* Follows a randomly generated route
* Continuously sends navigation data
* Communicates via a selected system (4G/5G/V2X)

---

## 📊 Metrics Collected

The system evaluates:

* ⏱️ **Latency (ms)**
* 📉 **Packet Loss (%)**
* 🧭 **Navigation Accuracy**
* 🚀 **Throughput (Mbps)**

---

## 📈 Performance Analysis

After simulation, results are visualized:

```python
plt.bar(df["latency"])
plt.bar(df["packet_loss"])
plt.bar(df["navigation_accuracy"])
plt.bar(df["throughput"])
```

---

## 🔄 Full Simulation Pipeline

```mermaid
sequenceDiagram
User->>System: Define Scenario (4G/5G/V2X)
System->>Map Engine: Load OSM Graph
System->>Vehicles: Initialize Fleet
Vehicles->>Network: Send Navigation Data
Network->>System: Apply Latency & Loss
System->>Analytics: Collect Metrics
Analytics->>User: Display Results
```

---

## 📦 Installation

```bash
pip install numpy pandas matplotlib osmnx
```

⚠️ Note: OSMnx requires additional dependencies like NetworkX.

---

## ▶️ How to Run

```bash
git clone https://github.com/your-username/its-simulation.git
cd its-simulation
python main.py
```

---

## 📊 Output Example

The simulation produces:

* Comparative charts of all communication systems
* Scenario-based performance tables
* Statistical summaries

---

## 🧪 Key Insights Expected

* ⚡ 5G provides lowest latency
* 🚗 V2X improves stability in mobility scenarios
* 📡 High network load significantly degrades 4G performance
* 🌐 Interference strongly affects packet loss rates

---

## 🔬 Research Applications

This project is useful for:

* Smart City Systems 🏙️
* Autonomous Vehicles 🚘
* 6G/5G Network Research 📶
* Vehicular Network Optimization 📊

---

## 🚀 Future Improvements

```mermaid
mindmap
  root((Future Work))
    AI Optimization
      Reinforcement Learning
      Adaptive Routing
    Network Expansion
      6G Simulation
      Edge Computing
    Real Deployment
      IoT Integration
      Cloud Simulation
    Visualization
      3D Traffic Simulation
      Real-time Dashboard
```

---

## ⚠️ Disclaimer

This project is a **simulation-based research model** and does not represent real-world safety-critical systems.

---

## 👨‍💻 Author

Developed as a research simulation for **Intelligent Transportation Systems (ITS)** and next-generation vehicular communication networks.

---

## ⭐ Support

If you like this project:

* ⭐ Star the repository
* 🍴 Fork it
* 🧠 Improve simulation accuracy

