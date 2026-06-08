# 🚗 ITS Communication Simulator

[![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)](https://www.python.org/)
[![OSMnx](https://img.shields.io/badge/OSMnx-1.3+-green.svg)](https://osmnx.readthedocs.io/)
[![NumPy](https://img.shields.io/badge/NumPy-1.19+-orange.svg)](https://numpy.org/)
[![License](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

A comprehensive simulation framework for evaluating vehicle-to-everything (V2X) communication technologies in intelligent transportation systems using real-world map data from OpenStreetMap.

---

## 📖 Overview

This project simulates different communication technologies (4G, 5G, V2X) in an Intelligent Transportation System environment. It uses real-world map data to create realistic vehicle movement patterns and evaluates key performance metrics under various network conditions including different load levels and interference scenarios.

The application serves as a research tool for:

* Evaluating communication technologies for autonomous vehicles
* Testing network resilience under different conditions
* Analyzing traffic management system performance
* Planning infrastructure for smart cities

---

## ✨ Features

### 📡 Communication Technologies

* **4G (LTE)** - Current generation cellular
* **5G (NR)** - Next-generation low latency
* **V2X** - Vehicle-to-Everything dedicated communication

### 🌐 Network Conditions

* **Network Load**: Low, Medium, High
* **Interference**: None, Low, High
* **Dynamic adjustments** to latency, packet loss, and throughput

### 🚗 Vehicle Simulation

* Real-world map integration using OSMnx
* Route planning on actual street networks
* Position tracking and movement
* Velocity modeling

### 📊 Performance Metrics

* **Latency** (milliseconds)
* **Packet Loss** (percentage)
* **Navigation Accuracy** (meters)
* **Throughput** (Mbps)

### 📈 Data Visualization

* Automatic plot generation
* Comparative bar charts
* Multi-metric analysis

---

## 🏗️ System Architecture

```text
OpenStreetMap
      │
      ▼
  OSMnx Loader
      │
      ▼
┌─────────────────────────────────┐
│     ITS Communication Simulator  │
│                                   │
│  ┌──────────┐    ┌────────────┐ │
│  │ Vehicles │────│  Network   │ │
│  │ (50+     │    │  Models    │ │
│  │  units)  │    │  4G/5G/V2X │ │
│  └──────────┘    └────────────┘ │
│       │                 │         │
│       ▼                 ▼         │
│  ┌──────────────────────────┐   │
│  │   Metrics Collection     │   │
│  └──────────────────────────┘   │
└─────────────────────────────────┘
      │
      ▼
 Visualization & Analysis
 (Matplotlib Charts)
```
---
### 📂 Project Structure
```text
its-communication-simulator/
│
├── sim.py                 # Main simulation script
├── requirements.txt       # Python dependencies
├── README.md             # Documentation
└── LICENSE               # MIT License
```

### 🧠 Data Model
Communication System
```text
python
class CommunicationSystem:
    system_type: str      # "4G", "5G", or "V2X"
    network_load: str     # "Low", "Medium", "High"
    interference: str     # "None", "Low", "High"
    latency: float        # milliseconds
    packet_loss: float    # percentage
    throughput: float     # Mbps
```
Vehicle
```text
python
class Vehicle:
    vehicle_id: int
    communication_system: CommunicationSystem
    position: np.array     # [x, y] coordinates
    velocity: float        # meters/second
    route: list           # Path nodes on map
```
Metrics Collected
```text
python
metrics = {
    "communication_type": [],  # 4G, 5G, V2X
    "network_load": [],        # Low, Medium, High
    "interference": [],        # None, Low, High
    "latency": [],             # ms
    "packet_loss": [],         # %
    "navigation_accuracy": [], # meters
    "throughput": []           # Mbps
}
```

### 🔌 Simulation Parameters
Configuration Constants
```text
python
NUM_VEHICLES = 50              # Number of vehicles in simulation
SIMULATION_TIME = 120          # Simulation duration (seconds)
COMMUNICATION_TYPES = ["4G", "5G", "V2X"]
NETWORK_LOAD_LEVELS = ["Low", "Medium", "High"]
INTERFERENCE_LEVELS = ["None", "Low", "High"]
```
Performance Characteristics
```text
Technology	Base Latency	Base Packet Loss	Base Throughput
4G	30-100 ms	0.1-1.0%	10-50 Mbps
5G	1-10 ms	0.01-0.1%	100-1000 Mbps
V2X	5-20 ms	0.05-0.5%	50-200 Mbps
```
Load & Interference Effects
```text
Condition	Latency	Packet Loss	Throughput
Medium Load	×1.5	×1.5	×0.7
High Load	×2.0	×2.0	×0.5
Low Interference	×1.2	×1.2	×0.8
High Interference	×1.5	×1.5	×0.6
```
🚀 Running the Simulation

Install Dependencies
```text
pip install -r requirements.txt
For Conda Users (Recommended for OSMnx)
conda create -n its-simulator python=3.9
conda activate its-simulator
conda install -c conda-forge osmnx networkx numpy pandas matplotlib
Run the Simulation
python sim.py
```
Sample Output
```text
Performance Metrics Summary:
   communication_type network_load interference     latency  packet_loss  navigation_accuracy   throughput
0                  4G          Low         None   45.234567     0.123456             12.345678   35.678901
1                  4G          Low          Low   54.123456     0.148148             15.432109   28.543210
2                  4G          Low         High   67.890123     0.185185             18.901234   21.408642
3                  4G       Medium         None   67.851852     0.185185             18.518519   24.975231
...
```
### 📊 Results Visualization
The script automatically generates a figure with four subplots:

1. Average Latency (ms)
Blue bar chart showing communication delays

2. Average Packet Loss (%)
Red bar chart showing data loss rates

3. Navigation Accuracy (meters)
Green bar chart showing positioning errors

4. Throughput (Mbps)
Purple bar chart showing data transfer rates

## 🗺️ Changing the Map Location
Edit the simulate_its_environment() function:

python
# Current location
map_graph = ox.graph_from_place("San Francisco, California, USA", network_type="drive")

# Other options:
map_graph = ox.graph_from_place("New York City, New York, USA", network_type="drive")
map_graph = ox.graph_from_place("London, UK", network_type="drive")
map_graph = ox.graph_from_place("Tokyo, Japan", network_type="drive")
map_graph = ox.graph_from_place("Berlin, Germany", network_type="drive")
🔧 Customization Options
Add New Communication Technology
python
COMMUNICATION_TYPES = ["4G", "5G", "V2X", "6G"]

# In CommunicationSystem._get_latency():
base_latency = {
    "4G": random.uniform(30, 100),
    "5G": random.uniform(1, 10),
    "V2X": random.uniform(5, 20),
    "6G": random.uniform(0.1, 1)   # Add this line
}[self.system_type]
Modify Vehicle Count
python
NUM_VEHICLES = 100  # Increase for denser traffic
Change Simulation Duration
python
SIMULATION_TIME = 300  # Run for 5 minutes
Export Results to CSV
Add this function:

python
def export_results(df):
    timestamp = time.strftime("%Y%m%d-%H%M%S")
    filename = f"its_results_{timestamp}.csv"
    df.to_csv(filename, index=False)
    print(f"Results saved to {filename}")

## 📚 Use Cases
1. Urban Traffic Management
Evaluate communication reliability for traffic light coordination and congestion management systems.

2. Autonomous Vehicle Testing
Assess navigation accuracy and communication latency for self-driving cars under different network conditions.

3. Emergency Vehicle Prioritization
Simulate priority communication channels for ambulances, fire trucks, and police vehicles.

4. Infrastructure Planning
Determine optimal placement of 5G towers and V2X roadside units based on coverage analysis.

5. Disaster Recovery Testing
Evaluate communication system resilience during high-interference scenarios (e.g., natural disasters).

## 🛠️ Technologies Used
Python - Core programming language

OSMnx - Real-world map data retrieval

NetworkX - Graph operations for routes

NumPy - Numerical computations

Pandas - Data analysis and management

Matplotlib - Visualization and plotting

GeoPandas - Geographic data handling

## 📋 Requirements
txt
osmnx>=1.3.0
networkx>=2.6.0
numpy>=1.19.0
pandas>=1.2.0
matplotlib>=3.3.0
geopandas>=0.10.0
shapely>=1.7.0
folium>=0.12.0

## 🎓 Learning Objectives
This project demonstrates:

Network simulation modeling

Real-world map data integration

Performance metric collection and analysis

Object-oriented programming in Python

Data visualization techniques

Communication protocol evaluation

Intelligent Transportation Systems concepts

## 🔮 Future Improvements
Potential enhancements include:

Real-time visualization with Folium maps

Multiple city comparison mode

Vehicle-to-vehicle (V2V) communication

Traffic congestion modeling

Weather condition effects

Edge computing simulation

Machine learning for predictive analysis

Database integration for result storage

Web-based dashboard for real-time monitoring

Docker containerization

CI/CD pipeline for automated testing

## ⚠️ Notes
First run: Will download map data (may take 1-2 minutes)

Internet connection: Required for map downloads

Memory usage: Large cities may require more RAM

Simulation time: Scales with number of vehicles and city size

## 📜 License
This project is licensed under the MIT License.


## 🙏 Acknowledgments
OpenStreetMap - Free map data

OSMnx - Python map processing

5GAA - 5G Automotive Association standards

IEEE - V2X communication standard
