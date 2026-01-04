---
title: Module 1 Chapter 2 - ROS2 Nodes, Topics, and Services
description: Advanced ROS2 communication patterns and implementation
tags: [ros2, nodes, topics, services, communication]
---

## Objectives
- Master ROS2 communication patterns: topics, services, and actions
- Implement complex node interactions
- Understand Quality of Service (QoS) settings and their impact

## Theory
ROS2 communication patterns form the backbone of distributed robot systems, enabling nodes to exchange information efficiently and reliably. Understanding these patterns is crucial for designing robust robotic applications.

**Topics** provide unidirectional, asynchronous communication perfect for streaming data like sensor readings, robot poses, or status messages. Publishers send messages to named topics, and subscribers receive messages from those topics. The communication is decoupled in time and space, allowing nodes to start and stop without affecting others.

**Services** enable request/response communication where a client sends a request to a service server and waits for a response. This synchronous pattern is suitable for operations with a clear beginning and end, such as changing robot parameters or requesting calculations.

**Actions** are designed for long-running tasks that require goal specification, continuous feedback, and the possibility of cancellation. They're ideal for navigation, manipulation, or calibration tasks that take significant time.

Quality of Service (QoS) settings allow fine-tuning communication characteristics:
- Reliability: Guarantees message delivery or fastest possible transmission
- Durability: Persistence of messages for late-joining subscribers
- History: How many messages to keep when using durability
- Lifespan: How long messages are kept before discarding

The middleware abstraction (DDS) handles the complexity of matching publishers and subscribers, managing network communication, and enforcing QoS policies across different computers and network topologies.

## Examples
### Topic Communication with Custom Message
```python
# Define custom message in msg/RobotStatus.msg
float64 battery_level
bool is_charging
int32[] joint_positions

# Publisher implementation
msg = RobotStatus()
msg.battery_level = 0.85
msg.is_charging = False
msg.joint_positions = [0, 45, -90]
publisher.publish(msg)
```

### Service Implementation
```python
# Define service in srv/CalculatePath.srv
geometry_msgs/Point start
geometry_msgs/Point goal
---
nav_msgs/Path path
geometry_msgs/Point[] waypoints
```

### Quality of Service Selection
- For sensor data: Best effort, keep last 10, volatile
- For important state: Reliable, keep last 1, transient local
- For configuration: Reliable, keep all, transient local

### Node Composition
Multiple nodes can be run in the same process for performance:
- Reduces message passing overhead
- Allows shared memory communication
- Improves real-time performance

## Simulation Steps
1. Design message types for your robot application
2. Implement publisher nodes for different sensor streams
3. Create subscriber nodes to process sensor data
4. Implement service servers for configuration and control
5. Test different QoS profiles for performance impact
6. Validate communication reliability in simulation
7. Measure latency and throughput of different patterns
8. Implement node composition for performance-critical components

## Exercises
1. Create a sensor fusion node that subscribes to multiple topics and publishes combined data
2. Implement a service for robot calibration that returns success/failure
3. Design appropriate QoS settings for different types of robot communication
4. Create a launch file that starts multiple related nodes with proper dependencies

## Summary
ROS2 communication patterns provide the foundation for distributed robotic systems. Understanding when and how to use topics, services, and actions, along with appropriate QoS settings, is essential for building efficient and reliable robot applications.