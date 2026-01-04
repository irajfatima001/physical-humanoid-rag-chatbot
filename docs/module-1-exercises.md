---
title: Module 1 Exercises - ROS2 Practical Applications
description: Exercises for the ROS2 module in Physical AI & Humanoid Robotics
tags: [ros2, exercises, robotics, communication]
---

## Objectives
- Apply ROS2 concepts learned in the module
- Practice creating nodes, publishers, and subscribers
- Implement services and actions for robot control
- Configure parameters and launch files for robot systems

## Theory
These exercises build upon the theoretical concepts learned in the ROS2 module, providing practical applications of the communication patterns, node architecture, and system organization in real-world robotics scenarios. The exercises are designed to reinforce understanding of distributed robotics systems and prepare students for more advanced integration with simulation and AI systems.

ROS2's communication patterns are essential for coordinating the complex behaviors required in Physical AI systems. Understanding how to effectively design these interactions is crucial for building robust, scalable robot applications. The exercises in this module emphasize:

- Asynchronous communication patterns for sensor data streaming
- Synchronous communication for configuration and control
- Goal-oriented communication for complex tasks with feedback
- System configuration and orchestration through launch files

## Examples
### Exercise Scenarios
- Robot fleet management system with multiple publishers and subscribers
- Multi-modal sensor data fusion using ROS2 topics
- Robot command and control system using services
- Complex navigation task using ROS2 actions
- Dynamic reconfiguration using parameters

### Implementation Approaches
- Modular design with focused single-responsibility nodes
- Efficient message design for performance-critical applications
- Quality of Service (QoS) configuration for different message types
- Error handling and graceful degradation in distributed systems

### ROS2 Python Code Samples

#### Basic Publisher Node
```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class RobotStatusPublisher(Node):
    def __init__(self):
        super().__init__('robot_status_publisher')
        self.publisher_ = self.create_publisher(String, 'robot_status', 10)
        timer_period = 1.0  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.status_counter = 0

    def timer_callback(self):
        msg = String()
        msg.data = f'Robot is operational - Status count: {self.status_counter}'
        self.publisher_.publish(msg)
        self.get_logger().info(f'Publishing: "{msg.data}"')
        self.status_counter += 1
```

#### Basic Subscriber Node
```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class RobotStatusSubscriber(Node):
    def __init__(self):
        super().__init__('robot_status_subscriber')
        self.subscription = self.create_subscription(
            String,
            'robot_status',
            self.listener_callback,
            10)
        self.subscription  # prevent unused variable warning

    def listener_callback(self, msg):
        self.get_logger().info(f'I heard: "{msg.data}"')
```

#### Service Server Implementation
```python
import rclpy
from rclpy.node import Node
from example_interfaces.srv import SetBool  # Standard service for demonstration

class RobotService(Node):
    def __init__(self):
        super().__init__('robot_service')
        self.srv = self.create_service(SetBool, 'robot_enable', self.enable_callback)

    def enable_callback(self, request, response):
        if request.data:
            self.get_logger().info('Enabling robot')
            response.success = True
            response.message = 'Robot enabled'
        else:
            self.get_logger().info('Disabling robot')
            response.success = True
            response.message = 'Robot disabled'
        return response
```

#### Action Server Implementation
```python
import rclpy
from rclpy.action import ActionServer
from rclpy.node import Node
from rclpy.callback_groups import ReentrantCallbackGroup

from example_interfaces.action import Fibonacci  # Standard action for demonstration

class RobotActionServer(Node):
    def __init__(self):
        super().__init__('robot_action_server')
        self._action_server = ActionServer(
            self,
            Fibonacci,
            'robot_fibonacci',
            self.execute_callback,
            callback_group=ReentrantCallbackGroup())

    def execute_callback(self, goal_handle):
        import time  # Import needed for the sleep function
        self.get_logger().info('Executing goal...')

        feedback_msg = Fibonacci.Feedback()
        feedback_msg.sequence = [0, 1]

        for i in range(1, goal_handle.request.order):
            if goal_handle.is_cancel_requested:
                goal_handle.canceled()
                self.get_logger().info('Goal canceled')
                return Fibonacci.Result()

            feedback_msg.sequence.append(
                feedback_msg.sequence[i] + feedback_msg.sequence[i-1])

            goal_handle.publish_feedback(feedback_msg)
            time.sleep(1)  # Simulate work

        goal_handle.succeed()
        result = Fibonacci.Result()
        result.sequence = feedback_msg.sequence
        self.get_logger().info(f'Result: {result.sequence}')

        return result
```

#### Parameter Usage Example
```python
import rclpy
from rclpy.node import Node

class RobotParameterNode(Node):
    def __init__(self):
        super().__init__('robot_parameter_node')

        # Declare parameters with default values and descriptions
        self.declare_parameter('max_speed', 1.0,
            'Maximum robot speed in m/s')
        self.declare_parameter('safety_distance', 0.5,
            'Minimum safe distance to obstacles in meters')

        # Get parameter values
        self.max_speed = self.get_parameter('max_speed').value
        self.safety_distance = self.get_parameter('safety_distance').value

        self.get_logger().info(f'Max speed: {self.max_speed}, Safety distance: {self.safety_distance}')
```

### Best Practices Demonstrated
- Proper node lifecycle management
- Resource management and cleanup
- Logging and debugging techniques
- Testing strategies for distributed systems

## Simulation Steps
1. Set up a ROS2 workspace for the exercises
2. Create a dedicated package for these exercises
3. Implement each exercise following ROS2 best practices
4. Test communication between nodes
5. Validate proper error handling and recovery
6. Document findings and performance characteristics
7. Optimize for real-time constraints if applicable

## Exercises
### Exercise 1: Multi-Sensor Data Fusion
Design and implement a system that receives sensor data from multiple sources (camera, LiDAR, IMU) and fuses this data into a coherent representation. Create separate nodes for each sensor simulator and a fusion node that combines the data.

Requirements:
- Create three publisher nodes simulating different sensors
- Implement a subscriber node that fuses the sensor data
- Use appropriate message types for each sensor modality
- Implement timestamp synchronization for data fusion

### Exercise 2: Robot Control Service
Create a service-based system for controlling a simulated robot. The service should accept high-level commands and return execution status. Implement both the service server and a client that uses the service.

Requirements:
- Define a custom service message for robot commands
- Implement service server with proper error handling
- Create client node that calls the service
- Handle service call failures gracefully

### Exercise 3: Navigation Action Server
Implement an action server for robot navigation that accepts a destination, provides feedback on progress, and returns the result. Include cancellation capabilities.

Requirements:
- Define a navigation action with goal, feedback, and result
- Implement action server with progress feedback
- Handle goal preemption and cancellation
- Create action client for testing

### Exercise 4: Parameter-Based Configuration
Create a robot system where various behaviors can be configured via parameters. Implement parameter validation and dynamic reconfiguration.

Requirements:
- Use ROS2 parameters for robot configuration
- Implement parameter validation callbacks
- Support dynamic parameter updates at runtime
- Create a parameter configuration node for management

### Exercise 5: Complex Launch System
Design a comprehensive launch file that starts multiple nodes with dependencies, parameter settings, and proper organization for a robot application.

Requirements:
- Organize nodes into logical groups
- Set parameters for each node
- Define dependencies between nodes
- Include monitoring and debugging tools

## Summary
These exercises provide hands-on experience with the core ROS2 concepts essential for Physical AI applications. Through these practical implementations, students will develop proficiency in designing distributed robotics systems that can effectively coordinate complex behaviors in real-world environments.