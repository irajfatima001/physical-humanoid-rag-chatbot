---
title: ROS2 Overview
description: Introduction to Robot Operating System 2 (ROS2) for Physical AI
tags: [ros2, robotics, middleware, communication]
---

## Objectives
- Understand the architecture and components of ROS2
- Identify key differences between ROS1 and ROS2
- Learn ROS2 concepts essential for Physical AI applications

## Theory
ROS2 (Robot Operating System 2) is a flexible framework for writing robot software that provides services designed for a heterogeneous computer cluster, including hardware abstraction, device drivers, libraries, visualizers, message-passing, package management, and more. Unlike traditional operating systems, ROS2 is middleware that provides hardware abstraction, device drivers, implementation of commonly used functionality, message-passing between processes, and package management.

Key architectural components of ROS2 include:
- DDS (Data Distribution Service): Provides the underlying communication infrastructure
- Nodes: Processes that perform computation and communicate via topics, services, and actions
- Topics: Unidirectional communication for streaming data
- Services: Bidirectional request/response communication
- Actions: Goal-oriented communication with feedback and status

ROS2 improves over ROS1 with:
- Real-time support for time-critical applications
- Multi-robot systems with native namespace handling
- Security features including authentication and encryption
- Better cross-platform support (Linux, Windows, macOS)

## Examples
### Basic ROS2 Architecture
In a simple mobile robot system:
- A node publishes laser scan data to the `/scan` topic
- A navigation node subscribes to `/scan` and `/odom` topics
- The navigation node provides a `/move_base` action server
- A UI node sends goals to the action server

### ROS2 Packages for Physical AI
- `rclpy`/`rclcpp`: Client libraries for Python/C++
- `tf2`: Transform library for coordinate frame management
- `nav2`: Navigation framework for mobile robots
- `moveit2`: Motion planning framework for manipulators
- `rosbridge_suite`: Web communication for remote interfaces

### Communication Patterns
- Topics for sensor data streaming (e.g., camera images, IMU data)
- Services for configuration changes (e.g., setting robot parameters)
- Actions for complex tasks with progress feedback (e.g., navigation goals)

## Simulation Steps
1. Install ROS2 (Humble Hawksbill recommended for Physical AI)
2. Set up a development workspace with `colcon`
3. Create a simple publisher/subscriber example
4. Implement a service for parameter configuration
5. Develop an action server for goal-oriented tasks
6. Integrate with simulation environment (Gazebo, Unity)
7. Test multi-robot scenarios with appropriate namespaces

## Exercises
1. Create a ROS2 package with a publisher and subscriber for sensor data
2. Implement a service for changing robot operational parameters
3. Design an action server for a robot task with feedback and cancellation support
4. Develop a launch file that starts multiple nodes for a robot system

## Summary
ROS2 provides the communication infrastructure essential for Physical AI systems, enabling modular design and integration of components. Understanding ROS2 concepts and architecture is fundamental to implementing distributed robotics applications that operate in the physical world. The middleware abstraction allows focusing on robot behavior while managing complex communication patterns efficiently.