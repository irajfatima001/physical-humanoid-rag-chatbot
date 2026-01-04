---
title: Lesson 1.4 - Parameters and Launch Files
sidebar_position: 6
---

# Lesson 1.4: Parameters and Launch Files

## Learning Objectives

After completing this lesson, students will be able to:
- Define parameters in ROS2 and understand their purpose
- Set and access parameters programmatically in nodes
- Use command-line tools to interact with parameters
- Create launch files to start multiple nodes with specific configurations
- Understand how to use parameters within launch files
- Manage complex node configurations using YAML files

## Prerequisites

- Understanding of ROS2 nodes, topics, services, and actions (completed Lessons 1.1-1.3)
- Python programming knowledge
- ROS2 environment properly set up

## Content

### Parameters in ROS2

Parameters in ROS2 provide a way to configure nodes at runtime. They allow you to change node behavior without recompiling the code. Parameters are key-value pairs that can be:
- Declared within a node
- Set when launching a node
- Changed during runtime

Parameters are useful for:
- Tuning algorithm parameters (gain values, thresholds, etc.)
- Configuration settings (device IDs, IP addresses, etc.)
- Runtime behavior adjustment

### Parameter Types

ROS2 supports several parameter types:
- Integer
- Double/Float
- Boolean
- String
- Lists of the above types

### Launch Files in ROS2

Launch files allow you to start multiple nodes with a single command and specific configurations. They are typically written in Python using the launch library, though XML and YAML formats are also supported.

Launch files can:
- Start multiple nodes simultaneously
- Pass arguments to nodes
- Set parameters for nodes
- Conditionally launch nodes based on conditions
- Include other launch files

### Using Parameters and Launch Files Together

Launch files can be parameterized, allowing you to create flexible launch configurations that can be reused with different parameter values. This is particularly useful for running the same system with different configurations.

## Examples

### Example 1: Using Parameters in a Node

```python
import rclpy
from rclpy.node import Node

class ParamNode(Node):

    def __init__(self):
        super().__init__('param_node')
        
        # Declare parameters with default values
        self.declare_parameter('frequency', 1.0)
        self.declare_parameter('robot_name', 'default_robot')
        self.declare_parameter('sensors_enabled', True)
        
        # Get parameter values
        self.frequency = self.get_parameter('frequency').value
        self.robot_name = self.get_parameter('robot_name').value
        self.sensors_enabled = self.get_parameter('sensors_enabled').value
        
        self.get_logger().info(f'Frequency: {self.frequency}')
        self.get_logger().info(f'Robot name: {self.robot_name}')
        self.get_logger().info(f'Sensors enabled: {self.sensors_enabled}')

def main(args=None):
    rclpy.init(args=args)
    node = ParamNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```

**Explanation**: This example shows how to declare, get, and use parameters in a ROS2 node.

### Example 2: Setting Parameters When Running a Node

```bash
# Command-line parameter setting
ros2 run my_package param_node --ros-args -p frequency:=5.0 -p robot_name:=turtlebot4

# Using parameter file
ros2 run my_package param_node --ros-args --params-file config/robot_params.yaml
```

### Example 3: Simple Launch File

```python
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='turtlesim',
            executable='turtlesim_node',
            name='sim',
            parameters=[
                {'background_r': 255},
                {'background_g': 255},
                {'background_b': 255}
            ]
        ),
        Node(
            package='turtlesim',
            executable='turtle_teleop_key',
            name='teleop',
            remappings=[
                ('/turtle1/cmd_vel', '/my_turtle/cmd_vel'),
            ],
            parameters=[
                {'use_sim_time': True}
            ]
        )
    ])
```

**Explanation**: This launch file starts two nodes (turtlesim and teleop) with specific parameters and remappings.

### Example 4: Launch File with Arguments

```python
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

def generate_launch_description():
    # Declare launch arguments
    background_r_launch_arg = DeclareLaunchArgument(
        'background_r',
        default_value='255',
        description='Background red value'
    )
    
    background_g_launch_arg = DeclareLaunchArgument(
        'background_g',
        default_value='255',
        description='Background green value'
    )
    
    return LaunchDescription([
        background_r_launch_arg,
        background_g_launch_arg,
        
        Node(
            package='turtlesim',
            executable='turtlesim_node',
            name='sim',
            parameters=[
                {'background_r': LaunchConfiguration('background_r')},
                {'background_g': LaunchConfiguration('background_g')},
                {'background_b': 255}
            ]
        )
    ])
```

**Explanation**: This launch file accepts arguments that are used to set parameters for the launched node.

### Example 5: Parameter File (YAML)

```yaml
turtlesim_node:
  ros__parameters:
    background_b: 255
    background_g: 255
    background_r: 255
    use_sim_time: false

teleop_turtle_node:
  ros__parameters:
    use_sim_time: false
    linear_axis: 1
    angular_axis: 0
    scale_angular: 2.0
    scale_linear: 2.0
```

**Explanation**: This YAML file defines parameters that can be loaded into nodes when launching.

## Exercises

### Exercise 1: Parameter Configuration
**Difficulty**: Medium

Create a ROS2 node that declares at least 5 different types of parameters (integer, double, boolean, string, list). The node should log the values of these parameters when they change during runtime.

**Expected Outcome**: A working node that can accept parameter changes and respond accordingly.

### Exercise 2: Launch File Creation
**Difficulty**: Medium

Create a launch file that starts multiple nodes from the ROS2 tutorials (publisher, subscriber, service server, service client) and configures them using parameters defined in the launch file.

**Expected Outcome**: A working launch file that starts multiple nodes with pre-configured parameters.

## References

- [ROS2 Tutorials - Using Parameters in a Class (Python)](https://docs.ros.org/en/rolling/Tutorials/Using-Parameters-In-A-Class-Python.html)
- [ROS2 Tutorials - Launch Files](https://docs.ros.org/en/rolling/Tutorials/Beginner-CLI-Tools/Creating-Launch-Files.html)
- [ROS2 Concepts - Parameters](https://docs.ros.org/en/rolling/Concepts/About-ROS-2-Parameters.html)
- [ROS2 Launch System Documentation](https://github.com/ros2/launch)

## Summary

Parameters and launch files are essential tools for configuring and starting ROS2 applications. Parameters allow runtime configuration of nodes without recompilation, while launch files enable the coordinated startup of multiple nodes with specific configurations. Together, they provide the flexibility needed to adapt robot applications to different scenarios and hardware configurations.

This concludes Module 1 on the Robotic Nervous System (ROS2). You now have a foundational understanding of ROS2 concepts including nodes, topics, services, actions, parameters, and launch files. In the next module, we'll explore how to create digital twins using simulation environments.