---
title: Lesson 1.3 - Services and Actions
sidebar_position: 5
---

# Lesson 1.3: Services and Actions

## Learning Objectives

After completing this lesson, students will be able to:
- Understand the difference between services and actions in ROS2
- Create service servers that respond to requests
- Create service clients that make requests
- Implement actions for long-running tasks with feedback
- Use command-line tools to interact with services and actions

## Prerequisites

- Understanding of ROS2 nodes and topics (completed Lessons 1.1 and 1.2)
- Python programming knowledge
- ROS2 environment properly set up

## Content

### Services in ROS2

Services provide a request-response communication pattern. Unlike the publish-subscribe pattern of topics, services allow for direct, synchronous communication between nodes.

A service consists of:
- A service definition (`.srv` file) that defines the request and response message types
- A service server that provides the service functionality
- A service client that calls the service

Services are appropriate for operations that:
- Have a clear request-response pattern
- Complete relatively quickly
- Don't need to be preempted

### Actions in ROS2

Actions are similar to services but are designed for long-running tasks. They provide:
- Feedback during execution
- The ability to abort/preempt the task
- Goal status reporting

An action consists of:
- An action definition (`.action` file) that defines goal, result, and feedback message types
- An action server that executes the action
- An action client that sends goals to the server

Actions are appropriate for operations that:
- Take a significant amount of time to complete
- Need to be preempted
- Should provide feedback during execution

### Service vs. Action Comparison

| Aspect | Service | Action |
|--------|---------|--------|
| Communication | Request-Response | Goal-Result-Feedback |
| Duration | Short-term | Long-term |
| Preemption | No | Yes |
| Feedback | No | Yes |
| Client-Server Interaction | Call once, get response | Send goal, receive feedback, get result |

## Examples

### Example 1: Service Definition

Example service definition file `AddTwoInts.srv`:

```
int64 a
int64 b
---
int64 sum
```

The part above the `---` line defines the request, and the part below defines the response.

### Example 2: Service Server

```python
from example_interfaces.srv import AddTwoInts
import rclpy
from rclpy.node import Node

class MinimalService(Node):

    def __init__(self):
        super().__init__('minimal_service')
        self.srv = self.create_service(AddTwoInts, 'add_two_ints', self.add_two_ints_callback)

    def add_two_ints_callback(self, request, response):
        response.sum = request.a + request.b
        self.get_logger().info('Incoming request\na: %d b: %d' % (request.a, request.b))
        return response

def main(args=None):
    rclpy.init(args=args)
    minimal_service = MinimalService()
    rclpy.spin(minimal_service)
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```

**Explanation**: This service server implements the AddTwoInts service, which adds two integers and returns the result.

### Example 3: Service Client

```python
from example_interfaces.srv import AddTwoInts
import rclpy
from rclpy.node import Node

class MinimalClientAsync(Node):

    def __init__(self):
        super().__init__('minimal_client_async')
        self.cli = self.create_client(AddTwoInts, 'add_two_ints')
        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('service not available, waiting again...')
        self.req = AddTwoInts.Request()

    def send_request(self, a, b):
        self.req.a = a
        self.req.b = b
        self.future = self.cli.call_async(self.req)
        rclpy.spin_until_future_complete(self, self.future)
        return self.future.result()

def main(args=None):
    rclpy.init(args=args)
    minimal_client = MinimalClientAsync()
    response = minimal_client.send_request(1, 2)
    minimal_client.get_logger().info('Result of add_two_ints: %d' % response.sum)
    minimal_client.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```

**Explanation**: This service client calls the AddTwoInts service and waits for the result.

### Example 4: Action Server (Basic Structure)

```python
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
        feedback_msg.sequence = [0, 1]
        
        for i in range(1, goal_handle.request.order):
            if goal_handle.is_cancel_requested:
                goal_handle.canceled()
                self.get_logger().info('Goal canceled')
                return Fibonacci.Result()
            
            feedback_msg.sequence.append(
                feedback_msg.sequence[i] + feedback_msg.sequence[i-1])
            
            self.get_logger().info('Publishing feedback: {0}'.format(feedback_msg.sequence))
            
            goal_handle.publish_feedback(feedback_msg)
            time.sleep(1)
        
        goal_handle.succeed()
        
        result = Fibonacci.Result()
        result.sequence = feedback_msg.sequence
        return result
```

**Explanation**: This action server generates a Fibonacci sequence, providing feedback during execution and handling cancellation requests.

## Exercises

### Exercise 1: Custom Service Implementation
**Difficulty**: Medium

Create a service that takes a string message and returns the reversed string. Implement both the service server and client, and test their functionality.

**Expected Outcome**: A working service that reverses strings with a server and client that can communicate properly.

### Exercise 2: Action with Feedback
**Difficulty**: Hard

Implement an action that counts from 0 to a specified number, providing feedback at each step. The action should be cancelable.

**Expected Outcome**: An action server and client that can start a counting sequence, provide feedback during counting, and allow for cancellation.

## References

- [ROS2 Tutorials - Writing a Simple Service and Client (Python)](https://docs.ros.org/en/rolling/Tutorials/Writing-A-Simple-Py-Service-And-Client.html)
- [ROS2 Tutorials - Writing an Action Server and Client (Python)](https://docs.ros.org/en/rolling/Tutorials/Writing-A-Simple-Py-Action-Server-And-Client.html)
- [ROS2 Concepts - Services](https://docs.ros.org/en/rolling/Concepts/About-ROS-2-Topics-Services-Actions-Parameters.html#services)
- [ROS2 Concepts - Actions](https://docs.ros.org/en/rolling/Concepts/About-ROS-2-Topics-Services-Actions-Parameters.html#actions)

## Summary

Services and actions are important communication patterns in ROS2 that complement topics. Services provide request-response communication for short-term operations, while actions are designed for long-running tasks that need feedback and preemption capabilities. Understanding these patterns is essential for designing complex robotic systems.

In the next lesson, we'll explore parameters and launch files, which are crucial for configuring and starting ROS2 applications.