---
title: Week 3 - ROS2 Architecture
description: Understanding the Robot Operating System 2 architecture and components
tags: [ros2, architecture, communication, middleware]
---

## Objectives
- Understand the architecture and design principles of ROS2
- Learn about nodes, topics, services, and actions in ROS2
- Implement basic ROS2 communication patterns

## Theory
ROS2 (Robot Operating System 2) is a flexible framework for writing robot software that provides services designed for a heterogeneous computer cluster. Unlike its predecessor, ROS2 is built on DDS (Data Distribution Service) which provides better support for real-time systems, multi-robot systems, and security.

The core architectural concepts in ROS2 include:
- Nodes: Processes that perform computation and communicate with other nodes
- Topics: Unidirectional communication channels for streaming data
- Services: Bidirectional request/response communication
- Actions: Goal-oriented communication with feedback and status
- Packages: Organizational unit for code, data, and configuration
- Launch files: Configuration for starting multiple nodes together

ROS2's design principles include:
- Distributed computing: Nodes can run on different machines
- Language independence: Support for multiple programming languages
- Real-time support: Better timing guarantees than ROS1
- Security: Built-in authentication and encryption capabilities

## Examples
### Node Implementation
In a simple mobile robot system, nodes might include:
- A sensor node publishing laser scan data to the `/scan` topic
- A navigation node subscribing to `/scan` and `/odom` topics
- A motion control node providing a `/move_base` action server

### Topic Communication
```python
# Publisher
publisher = node.create_publisher(LaserScan, '/scan', 10)

# Subscriber
subscription = node.create_subscription(LaserScan, '/scan', callback, 10)
```

### Service Definition
Services allow for request/response communication patterns where a client requests a specific action and receives a response.

### Action Implementation
Actions are used for long-running tasks that provide feedback during execution and can be canceled if needed.

### Surface Learning Examples (Week Focus)
- Simple publisher/subscriber pair for sensor data
- Basic service to change robot LED status (on/off)
- Action server for rotating robot 90 degrees with feedback
- Parameter server for adjusting robot speeds dynamically
- Launch file that starts robot simulator and basic navigation stack
- Simple robot controller that responds to velocity commands
- Node that transforms sensor data from one format to another
- Basic logging node that records sensor readings to a file

## Simulation Steps
1. Install ROS2 (Humble Hawksbill recommended) and set up environment
2. Create a basic workspace with `colcon`
3. Implement a simple publisher/subscriber example
4. Create a service for robot parameter configuration
5. Develop an action server for navigation tasks
6. Test communication in simulation environment
7. Validate node communication using ROS2 tools (ros2 topic, ros2 service, etc.)

## Exercises
1. Create a ROS2 node that publishes sensor data and another that subscribes to it
2. Implement a service for changing robot operational parameters
3. Design an action server for a robot task with feedback and cancellation support

## Summary
ROS2 provides the communication infrastructure essential for Physical AI systems. Understanding its architecture and communication patterns is fundamental for implementing distributed robotics applications. This week's concepts form the foundation for all future communication in the robot systems we'll develop.