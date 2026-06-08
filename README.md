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
