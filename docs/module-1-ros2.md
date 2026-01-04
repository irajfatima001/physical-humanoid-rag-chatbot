---
title: Module 1 - Robotic Nervous System (ROS2)
description: Introduction to Robot Operating System 2 for Physical AI applications
tags: [ros2, robotics, communication, middleware]
---

## Objectives
- Understand fundamental ROS2 concepts and architecture for robotics
- Learn how to create and manage ROS2 nodes for robot communication
- Implement topic-based publisher-subscriber patterns for sensor data
- Design service-based request-response interactions for control
- Configure parameters and launch files for robot systems

## Theory
ROS2 (Robot Operating System 2) is the next generation of the Robot Operating System, designed specifically to address the limitations of ROS1 while maintaining its flexibility and modularity. ROS2 is built on DDS (Data Distribution Service), providing better support for real-time systems, multi-robot systems, and security.

The core architectural elements of ROS2 include:
- Nodes: Processes that perform computation and communicate with other nodes
- Packages: Organizational unit for code, data, and configuration
- Topics: Unidirectional communication channels for streaming data
- Services: Bidirectional request/response communication
- Actions: Goal-oriented communication with feedback and status
- Parameters: Configuration values accessible to nodes
- Launch files: Configuration for starting multiple nodes together

ROS2's design principles for Physical AI systems include:
- Distributed computing: Nodes can run on different machines
- Language independence: Support for multiple programming languages
- Real-time support: Better timing guarantees than ROS1
- Security: Built-in authentication and encryption capabilities
- Quality of Service (QoS): Configurable communication behavior

DDS (Data Distribution Service) provides the underlying communication infrastructure that enables:
- Language independence
- Platform independence
- Quality of Service (QoS) settings
- Real-time support
- Multi-robot communication without single points of failure

For Physical AI applications, ROS2 provides:
- Hardware abstraction layers for different sensors and actuators
- Device drivers for common robotics hardware
- Libraries for common functionality
- Message-passing for distributed computation
- Package management for code organization
- Tools for visualization and debugging

## Examples
### Basic Node Structure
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

def main(args=None):
    rclpy.init(args=args)
    minimal_publisher = MinimalPublisher()
    rclpy.spin(minimal_publisher)
    minimal_publisher.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```

### Publisher-Subscriber Pattern
```python
# Publisher implementation
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class RobotStatusPublisher(Node):
    def __init__(self):
        super().__init__('robot_status_publisher')
        self.publisher = self.create_publisher(String, 'robot_status', 10)
        timer_period = 1.0  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)

    def timer_callback(self):
        msg = String()
        msg.data = f'Robot status: OK, battery: 85%'
        self.publisher.publish(msg)
        self.get_logger().info(f'Publishing: {msg.data}')

# Subscriber implementation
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
        self.get_logger().info(f'Subscribed robot status: {msg.data}')
```

### Service Implementation
```python
# Service definition (in srv/AddTwoInts.srv)
int64 a
int64 b
---
int64 sum

# Service server implementation
class AddTwoIntsService(Node):
    def __init__(self):
        super().__init__('add_two_ints_server')
        self.srv = self.create_service(AddTwoInts, 'add_two_ints', self.add_two_ints_callback)

    def add_two_ints_callback(self, request, response):
        response.sum = request.a + request.b
        self.get_logger().info(f'Returning {response.sum}')
        return response

# Service client implementation
class AddTwoIntsClientAsync(Node):
    def __init__(self):
        super().__init__('add_two_ints_client_async')
        self.cli = self.create_client(AddTwoInts, 'add_two_ints')
        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Service not available, waiting again...')
        self.req = AddTwoInts.Request()

    def send_request(self, a, b):
        self.req.a = a
        self.req.b = b
        self.future = self.cli.call_async(self.req)
        rclpy.spin_until_future_complete(self, self.future)
        return self.future.result()
```

### Action Implementation
```python
# Action definition (in action/Fibonacci.action)
int32 order
---
int32[] sequence
---
int32[] partial_sequence

# Action server implementation
import rclpy
import time
from rclpy.action import ActionServer
from rclpy.node import Node
from example_interfaces.action import Fibonacci

class FibonacciActionServer(Node):
    def __init__(self):
        super().__init__('fibonacci_action_server')
        self._action_server = ActionServer(
            self,
            Fibonacci,
            'fibonacci',
            self.execute_callback)

    def execute_callback(self, goal_handle):
        self.get_logger().info('Executing goal...')

        feedback_msg = Fibonacci.Feedback()
        feedback_msg.partial_sequence = [0, 1]

        for i in range(1, goal_handle.request.order):
            if goal_handle.is_cancel_requested:
                goal_handle.canceled()
                self.get_logger().info('Goal canceled')
                return Fibonacci.Result()

            feedback_msg.partial_sequence.append(
                feedback_msg.partial_sequence[i] + feedback_msg.partial_sequence[i-1])

            goal_handle.publish_feedback(feedback_msg)
            time.sleep(1)  # Simulate work

        goal_handle.succeed()
        result = Fibonacci.Result()
        result.sequence = feedback_msg.partial_sequence
        self.get_logger().info(f'Returning result: {result.sequence}')

        return result
```

### Quality of Service Settings
Different QoS profiles allow for different communication characteristics:
- Reliability: Reliable vs. Best effort
- Durability: Volatile vs. Transient local
- History: Keep last vs. Keep all
- Deadline: Maximum time between publications

### Parameters Implementation
```python
# Using ROS2 parameters
from rclpy.node import Node
from rclpy.parameter import Parameter
from rcl_interfaces.msg import SetParametersResult

class ParameterNode(Node):
    def __init__(self):
        super().__init__('parameter_node')

        # Declare parameters with default values and descriptions
        self.declare_parameter('robot_speed', 1.0,
            'Maximum robot speed in m/s')
        self.declare_parameter('safety_distance', 0.5,
            'Minimum safe distance to obstacles in meters')

        # Get parameter values
        self.speed = self.get_parameter('robot_speed').value
        self.safety_distance = self.get_parameter('safety_distance').value

        # Callback for parameter changes
        self.add_on_set_parameters_callback(self.parameter_callback)

    def parameter_callback(self, params):
        for param in params:
            if param.name == 'robot_speed':
                if param.value > 2.0:
                    return SetParametersResult(successful=False,
                        reason='Speed too high')
        return SetParametersResult(successful=True)
```

## Simulation Steps
1. Install ROS2 (Humble Hawksbill recommended) and set up environment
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
5. Implement a service for robot parameter configuration

## Summary
ROS2 provides the communication infrastructure essential for Physical AI systems. Understanding its architecture and communication patterns is fundamental for implementing distributed robotics applications that operate in the physical world. This module provides the foundational knowledge needed to develop more complex robotic systems in subsequent modules.

This module consists of several lessons covering the core concepts of ROS2:

1. [Lesson 1: ROS2 Introduction](./module-1-lesson-1-ros2-intro.md)
2. [Lesson 2: Nodes and Topics](./module-1-lesson-2-nodes-topics.md)
3. [Lesson 3: Services and Actions](./module-1-lesson-3-services-actions.md)
4. [Lesson 4: Parameters and Launch Files](./module-1-lesson-4-parameters-launch.md)

## Prerequisites
- Basic programming knowledge (Python or C++)
- Understanding of distributed systems concepts

## Exercises
- [Exercise 1.1: Basic Publisher/Subscriber](./module-1-exercise-1-pub-sub.md)
- [Exercise 1.2: Service Integration](./module-1-exercise-2-service.md)

## References
- [ROS2 Documentation References](./module-1-references.md)
- [Hardware Requirements for ROS2](./hardware-requirements-ros2.md)

## Next Steps
After completing this module, students will be able to create a basic ROS2 workspace and understand how different robot components communicate with each other. This foundational knowledge is essential for the subsequent modules on simulation and AI integration.