
import random
import time
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import osmnx as ox  # For real-world map data

# Constants
NUM_VEHICLES = 50  # Increased number of vehicles
SIMULATION_TIME = 120  # Simulation time in seconds
COMMUNICATION_TYPES = ["4G", "5G", "V2X"]  # Communication systems to simulate
NETWORK_LOAD_LEVELS = ["Low", "Medium", "High"]  # Network load scenarios
INTERFERENCE_LEVELS = ["None", "Low", "High"]  # Interference scenarios

# Metrics to collect
metrics = {
    "communication_type": [],
    "network_load": [],
    "interference": [],
    "latency": [],
    "packet_loss": [],
    "navigation_accuracy": [],
    "throughput": []
}

class CommunicationSystem:
    def __init__(self, system_type, network_load, interference):
        self.system_type = system_type
        self.network_load = network_load
        self.interference = interference
        self.latency = self._get_latency()
        self.packet_loss = self._get_packet_loss()
        self.throughput = self._get_throughput()

    def _get_latency(self):
        base_latency = {
            "4G": random.uniform(30, 100),
            "5G": random.uniform(1, 10),
            "V2X": random.uniform(5, 20)
        }[self.system_type]

        # Adjust latency based on network load
        if self.network_load == "Medium":
            base_latency *= 1.5
        elif self.network_load == "High":
            base_latency *= 2.0

        # Adjust latency based on interference
        if self.interference == "Low":
            base_latency *= 1.2
        elif self.interference == "High":
            base_latency *= 1.5

        return base_latency

    def _get_packet_loss(self):
        base_packet_loss = {
            "4G": random.uniform(0.1, 1.0),
            "5G": random.uniform(0.01, 0.1),
            "V2X": random.uniform(0.05, 0.5)
        }[self.system_type]

        # Adjust packet loss based on network load
        if self.network_load == "Medium":
            base_packet_loss *= 1.5
        elif self.network_load == "High":
            base_packet_loss *= 2.0

        # Adjust packet loss based on interference
        if self.interference == "Low":
            base_packet_loss *= 1.2
        elif self.interference == "High":
            base_packet_loss *= 1.5

        return base_packet_loss

    def _get_throughput(self):
        base_throughput = {
            "4G": random.uniform(10, 50),
            "5G": random.uniform(100, 1000),
            "V2X": random.uniform(50, 200)
        }[self.system_type]

        # Adjust throughput based on network load
        if self.network_load == "Medium":
            base_throughput *= 0.7
        elif self.network_load == "High":
            base_throughput *= 0.5

        # Adjust throughput based on interference
        if self.interference == "Low":
            base_throughput *= 0.8
        elif self.interference == "High":
            base_throughput *= 0.6

        return base_throughput

    def send_data(self, data):
        if random.random() < self.packet_loss / 100:
            return None  # Packet lost
        time.sleep(self.latency / 1000)  # Simulate latency
        return data

class Vehicle:
    def __init__(self, vehicle_id, communication_system, map_graph):
        self.vehicle_id = vehicle_id
        self.communication_system = communication_system
        self.map_graph = map_graph
        self.position = self._get_random_position()
        self.velocity = random.uniform(10, 30)  # Velocity in m/s
        self.route = self._generate_route()

    def _get_random_position(self):
        # Get a random node from the map graph
        nodes = list(self.map_graph.nodes())
        random_node = random.choice(nodes)
        return np.array([self.map_graph.nodes[random_node]['x'], self.map_graph.nodes[random_node]['y']])

    def _generate_route(self):
        # Generate a random route on the map
        nodes = list(self.map_graph.nodes())
        start = random.choice(nodes)
        end = random.choice(nodes)
        route = ox.shortest_path(self.map_graph, start, end)
        return route

    def update_position(self, time_elapsed):
        # Move along the route
        if self.route:
            next_node = self.route.pop(0)
            self.position = np.array([self.map_graph.nodes[next_node]['x'], self.map_graph.nodes[next_node]['y']])
        else:
            self.route = self._generate_route()  # Generate a new route when the current one ends

    def send_navigation_data(self):
        data = {
            "vehicle_id": self.vehicle_id,
            "position": self.position.tolist(),
            "timestamp": time.time()
        }
        return self.communication_system.send_data(data)

def simulate_its_environment(communication_type, network_load, interference):
    # Load real-world map data (e.g., for a city like San Francisco)
    try:
        map_graph = ox.graph_from_place("San Francisco, California, USA", network_type="drive")
    except Exception as e:
        print(f"Error loading map data: {e}")
        return

    vehicles = [Vehicle(i, CommunicationSystem(communication_type, network_load, interference), map_graph) for i in range(NUM_VEHICLES)]

    latency_data = []
    packet_loss_data = []
    navigation_accuracy_data = []
    throughput_data = []

    start_time = time.time()
    while time.time() - start_time < SIMULATION_TIME:
        for vehicle in vehicles:
            vehicle.update_position(1)  # Update position every second
            sent_data = vehicle.send_navigation_data()

            if sent_data is not None:
                latency = (time.time() - sent_data["timestamp"]) * 1000  # Latency in milliseconds
                latency_data.append(latency)
                navigation_accuracy = np.linalg.norm(vehicle.position - np.array([0.0, 0.0]))  # Distance from origin
                navigation_accuracy_data.append(navigation_accuracy)
                throughput_data.append(vehicle.communication_system.throughput)
            else:
                packet_loss_data.append(1)  # Packet lost

        time.sleep(1)  # Simulate time step

    # Calculate average metrics
    avg_latency = np.mean(latency_data) if latency_data else 0
    avg_packet_loss = (len(packet_loss_data) / (len(packet_loss_data) + len(latency_data))) * 100 if latency_data else 100
    avg_navigation_accuracy = np.mean(navigation_accuracy_data) if navigation_accuracy_data else 0
    avg_throughput = np.mean(throughput_data) if throughput_data else 0

    # Store metrics
    metrics["communication_type"].append(communication_type)
    metrics["network_load"].append(network_load)
    metrics["interference"].append(interference)
    metrics["latency"].append(avg_latency)
    metrics["packet_loss"].append(avg_packet_loss)
    metrics["navigation_accuracy"].append(avg_navigation_accuracy)
    metrics["throughput"].append(avg_throughput)

def analyze_metrics(metrics):
    # Convert metrics to a DataFrame for analysis
    df = pd.DataFrame(metrics)

    # Print summary
    print("Performance Metrics Summary:")
    print(df)

    # Plot metrics
    plt.figure(figsize=(12, 8))

    plt.subplot(2, 2, 1)
    plt.bar(df.index, df["latency"], color='blue')
    plt.title("Average Latency (ms)")
    plt.xlabel("Scenario")
    plt.ylabel("Latency (ms)")

    plt.subplot(2, 2, 2)
    plt.bar(df.index, df["packet_loss"], color='red')
    plt.title("Average Packet Loss (%)")
    plt.xlabel("Scenario")
    plt.ylabel("Packet Loss (%)")

    plt.subplot(2, 2, 3)
    plt.bar(df.index, df["navigation_accuracy"], color='green')
    plt.title("Average Navigation Accuracy (meters)")
    plt.xlabel("Scenario")
    plt.ylabel("Navigation Accuracy (meters)")

    plt.subplot(2, 2, 4)
    plt.bar(df.index, df["throughput"], color='purple')
    plt.title("Average Throughput (Mbps)")
    plt.xlabel("Scenario")
    plt.ylabel("Throughput (Mbps)")

    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    for comm_type in COMMUNICATION_TYPES:
        for load in NETWORK_LOAD_LEVELS:
            for interference in INTERFERENCE_LEVELS:
                simulate_its_environment(comm_type, load, interference)

    analyze_metrics(metrics)