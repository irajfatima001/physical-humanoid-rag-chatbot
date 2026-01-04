---
title: Module 1 Chapter 1 - ROS2 Basics
description: Introduction to Robot Operating System 2 fundamentals
tags: [ros2, basics, communication, middleware]
---

## Objectives
- Understand fundamental ROS2 concepts and architecture
- Learn about nodes, packages, and the build system
- Implement a first ROS2 application

## Theory
ROS2 (Robot Operating System 2) is the next generation of the Robot Operating System, designed to address the limitations of ROS1 while maintaining its flexibility and modularity. ROS2 is built on DDS (Data Distribution Service), providing better support for real-time systems, multi-robot systems, and security.

Key architectural elements of ROS2 include:
- Nodes: Processes that perform computation and communicate with other nodes
- Packages: Organizational unit for code, data, and configuration
- Topics: Unidirectional communication channels for streaming data
- Services: Bidirectional request/response communication
- Actions: Goal-oriented communication with feedback and status
- Parameters: Configuration values accessible to nodes
- Launch files: Configuration for starting multiple nodes together

The build system in ROS2 uses colcon, which provides parallel building of packages in a workspace. Each package contains a package.xml file describing dependencies and metadata, and either CMakeLists.txt (for C++) or setup.py/pyproject.toml (for Python).

DDS (Data Distribution Service) provides the underlying communication infrastructure that enables:
- Language independence
- Platform independence
- Quality of Service (QoS) settings
- Real-time support
- Multi-robot communication without single points of failure

## Examples
### Basic Node Creation
```python
import rclpy
from rclpy.node import Node

class MinimalPublisher(Node):
    def __init__(self):
        super().__init__('minimal_publisher')
        self.publisher = self.create_publisher(String, 'topic', 10)
        timer_period = 0.5  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)

    def timer_callback(self):
        msg = String()
        msg.data = 'Hello World'
        self.publisher.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    minimal_publisher = MinimalPublisher()
    rclpy.spin(minimal_publisher)
    minimal_publisher.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```

### Package Structure
```
my_robot_package/
├── CMakeLists.txt
├── package.xml
├── src/
├── include/
├── launch/
├── config/
├── test/
└── setup.py  # For Python packages
```

### Quality of Service Settings
Different QoS profiles allow for different communication characteristics:
- Reliability: Reliable vs. Best effort
- Durability: Volatile vs. Transient local
- History: Keep last vs. Keep all

## Simulation Steps
1. Install ROS2 (Humble Hawksbill recommended)
2. Create a new workspace: `mkdir -p ~/ros2_ws/src && cd ~/ros2_ws`
3. Source ROS2 environment: `source /opt/ros/humble/setup.bash`
4. Create a new package: `ros2 pkg create --build-type ament_python my_first_package`
5. Implement a simple publisher and subscriber
6. Build the workspace: `colcon build --packages-select my_first_package`
7. Source the workspace: `source install/setup.bash`
8. Run the nodes: `ros2 run my_first_package publisher_node`

## Exercises
1. Create a ROS2 package with a simple publisher and subscriber
2. Add a parameter to control the publishing rate
3. Create a launch file to start both nodes together
4. Use ros2 topic commands to monitor communication

## Summary
This chapter introduced the fundamental components of ROS2 and demonstrated how to create your first ROS2 application. Understanding these basics is essential for developing more complex robotic systems in subsequent chapters and modules.