---
title: Week 4 - ROS2 Packages and Python Integration
description: Creating and managing ROS2 packages with Python
tags: [ros2, packages, python, development]
---

## Objectives
- Create and structure ROS2 packages for robot applications
- Implement ROS2 nodes in Python
- Integrate Python libraries with ROS2 systems

## Theory
ROS2 packages are the fundamental building blocks of ROS-based applications. A package contains libraries, executables, configuration files, and documentation that serve a specific purpose. Proper package structure and organization are essential for developing maintainable and reusable robot software.

A ROS2 package typically includes:
- `package.xml`: Package metadata and dependencies
- `CMakeLists.txt` or `setup.py`: Build configuration
- `src/`: Source code directories
- `launch/`: Launch files to start multiple nodes
- `config/`: Configuration files
- `test/`: Unit and integration tests
- `doc/`: Documentation files

Python nodes in ROS2 leverage the `rclpy` client library, which provides Python bindings for ROS2. This enables rapid prototyping and integration with Python's extensive ecosystem of scientific and machine learning libraries.

Effective Python integration in ROS2 involves:
- Using ROS2 message types for communication
- Managing asynchronous operations with callbacks
- Integrating external libraries like NumPy, OpenCV, and TensorFlow
- Following ROS2 best practices for Python development

## Examples
### Package Creation
```bash
ros2 pkg create --build-type ament_python my_robot_package
```

### Python Node Structure
```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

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
```

### Launch File
```python
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='my_robot_package',
            executable='my_node',
            name='my_node'
        )
    ])
```

### Surface Learning Examples (Week Focus)
- Robot sensor data logger using Python and CSV output
- Python node for converting sensor data formats using NumPy
- Simple robot controller using Python math libraries
- Image processing node using OpenCV in Python
- Launch file to start multiple robot nodes simultaneously
- Python service for calculating robot trajectory parameters
- Diagnostic node that monitors and reports system status
- Parameter configuration node using Python dictionaries

## Simulation Steps
1. Create a new ROS2 package structure using `ros2 pkg create`
2. Implement basic publisher and subscriber nodes in Python
3. Add dependencies to `package.xml` and `setup.py`
4. Create launch files to start multiple nodes together
5. Implement a node that integrates with Python libraries (e.g., NumPy, OpenCV)
6. Test the package in a simulation environment
7. Validate communication between nodes using ROS2 tools

## Exercises
1. Create a new ROS2 package with a Python node that processes sensor data
2. Implement a launch file that starts multiple related nodes
3. Integrate an external Python library (e.g., OpenCV) into a ROS2 node
4. Add unit tests for your ROS2 nodes

## Summary
ROS2 packages provide the organizational structure for robot software, with Python enabling rapid development and integration with the extensive Python ecosystem. Understanding package creation and Python integration is essential for developing functional robot applications that leverage both ROS2's communication infrastructure and Python's rich libraries.