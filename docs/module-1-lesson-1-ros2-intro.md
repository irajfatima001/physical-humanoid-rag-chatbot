---
title: Lesson 1.1 - ROS2 Introduction
sidebar_position: 3
---

import {LessonTemplate} from './lesson-template.md';

# Lesson 1.1: ROS2 Introduction

## Learning Objectives

After completing this lesson, students will be able to:
- Define what ROS2 is and its role in robotics
- Explain the evolution from ROS1 to ROS2
- Identify key ROS2 concepts: nodes, topics, services, actions, parameters
- Understand the architecture and communication patterns in ROS2

## Prerequisites

- Basic programming knowledge
- Understanding of distributed systems concepts

## Content

### What is ROS2?

ROS2 (Robot Operating System 2) is not an operating system but rather a collection of libraries, tools, and conventions that provide a framework for building robotic applications. It's designed to provide:

- Hardware abstraction
- Device drivers
- Libraries for common robot functions
- Message-passing between processes
- Package management

### Evolution from ROS1 to ROS2

ROS2 addresses several limitations of ROS1:

1. **Real-time support**: ROS2 provides better support for real-time systems.
2. **Multi-machine communication**: Improved communication across multiple machines.
3. **Commercial deployment**: Better support for commercial and industrial applications.
4. **Security**: Built-in security features for communication and access control.
5. **Quality of Service (QoS)**: Configurable communication patterns with different reliability and performance characteristics.

### Key Concepts in ROS2

#### Nodes

A node is an executable that uses ROS2 to communicate with other nodes. Nodes are organized into packages, which structure the code in a reusable way. In a well-designed system, each node should have a single purpose.

#### Topics and Messages

Topics are named buses over which nodes exchange messages. A node can publish messages to a topic or subscribe to a topic to receive messages. This creates a publisher-subscriber communication pattern that is fundamental to ROS2.

#### Services

Services provide a request-response communication pattern. A service client sends a request message to a service server, which processes the request and returns a response message.

#### Actions

Actions are similar to services but are designed for long-running tasks. They can be preempted and provide feedback during execution.

#### Parameters

Parameters are configuration values that nodes can use and modify at runtime. They are stored in a central parameter server and accessed through the parameters API.

### Communication Architecture

ROS2 uses the Data Distribution Service (DDS) as its communication middleware. DDS provides:

- Publish/subscribe messaging
- Service calls
- Discovery
- Quality of Service (QoS) policies

## Examples

### Example 1: Basic Node Structure

```python
import rclpy
from rclpy.node import Node

class MinimalPublisher(Node):

    def __init__(self):
        super().__init__('minimal_publisher')
        self.publisher_ = self.create_publisher(String, 'topic', 10)
        timer_period = 0.5  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.i = 0

    def timer_callback(self):
        msg = String()
        msg.data = 'Hello World: %d' % self.i
        self.publisher_.publish(msg)
        self.get_logger().info('Publishing: "%s"' % msg.data)
        self.i += 1

def main(args=None):
    rclpy.init(args=args)
    minimal_publisher = MinimalPublisher()
    rclpy.spin(minimal_publisher)
    minimal_publisher.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```

**Explanation**: This example shows a basic ROS2 publisher node. The node creates a publisher that sends messages to the 'topic' every 0.5 seconds. The node inherits from the Node class and implements the necessary callbacks.

## Exercises

### Exercise 1: Node Creation
**Difficulty**: Easy

Create a new ROS2 node called 'listener' that subscribes to the topic in the example above and prints the received messages to the console.

**Expected Outcome**: A working subscriber node that receives and prints messages from the publisher.

## References

- [ROS2 Documentation - Concepts](https://docs.ros.org/en/rolling/Concepts.html)
- [ROS2 Tutorials - Beginners](https://docs.ros.org/en/rolling/Tutorials/Beginner-CLI-Tools.html)
- [DDS Standard](https://www.omg.org/spec/DDS/)

## Summary

ROS2 is a framework for building robotic applications that addresses limitations in ROS1. Key concepts include nodes, topics, services, actions, and parameters. The communication architecture is built on DDS, providing flexible and configurable communication patterns.

This lesson introduced the fundamental concepts of ROS2 and provided a basic example of a publisher node. In the next lesson, we'll explore nodes and topics in more depth.