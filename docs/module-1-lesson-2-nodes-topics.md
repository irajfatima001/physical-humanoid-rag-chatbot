---
title: Lesson 1.2 - Nodes and Topics
sidebar_position: 4
---

# Lesson 1.2: Nodes and Topics

## Learning Objectives

After completing this lesson, students will be able to:
- Define what nodes and topics are in ROS2
- Create a publisher node that sends messages
- Create a subscriber node that receives messages
- Understand the publish-subscribe communication pattern
- Launch nodes and view active topics

## Prerequisites

- Basic understanding of ROS2 concepts (completed Lesson 1.1)
- Python programming knowledge
- ROS2 environment properly set up

## Content

### Nodes in ROS2

A node is an executable that uses ROS2 to communicate with other nodes. Nodes are the fundamental building blocks of a ROS2 program. In a well-designed system, each node would have a minimal role (e.g., controlling a laser scanner, subscribing to pose information, etc.). Multiple nodes are usually combined to form a complete robot application.

Nodes are organized into packages, which structure the code in a reusable way. Each node contains:
- The ability to create and use ROS2 clients (publishers, subscribers, services, etc.)
- The ability to get and set parameters
- The ability to perform logging operations

### Topics in ROS2

Topics are named buses over which nodes exchange messages. Topics are a part of the ROS2 graph, which refers to the collection of nodes and the connections between them that allow them to communicate.

A node can publish messages to a topic or subscribe to a topic to receive messages. This is the publish/subscribe messaging model that ROS2 is built upon.

### Publisher-Subscriber Pattern

The publisher-subscriber pattern is fundamental to ROS2. Publishers send messages to topics without knowledge of which subscribers, if any, are listening. Subscribers receive messages from topics they have subscribed to, without knowledge of which publishers are sending those messages.

This loose coupling allows for flexible and distributed system design.

### Quality of Service (QoS) Settings

In ROS2, Quality of Service (QoS) settings allow you to specify the behavior of topic communications. This is particularly important for real-time systems or systems where reliability is crucial.

## Examples

### Example 1: Publisher Node

```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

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

**Explanation**: This example creates a publisher node that publishes String messages to the 'topic' at a rate of 2 Hz. The publisher is created with a queue size of 10.

### Example 2: Subscriber Node

```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class MinimalSubscriber(Node):

    def __init__(self):
        super().__init__('minimal_subscriber')
        self.subscription = self.create_subscription(
            String,
            'topic',
            self.listener_callback,
            10)
        self.subscription  # prevent unused variable warning

    def listener_callback(self, msg):
        self.get_logger().info('I heard: "%s"' % msg.data)

def main(args=None):
    rclpy.init(args=args)
    minimal_subscriber = MinimalSubscriber()
    rclpy.spin(minimal_subscriber)
    minimal_subscriber.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```

**Explanation**: This example creates a subscriber node that listens to messages on the 'topic'. When a message is received, it is logged to the console.

## Exercises

### Exercise 1: Publisher-Subscriber Pair
**Difficulty**: Medium

Create a publisher node that publishes velocity commands (geometry_msgs/Twist) and a subscriber that receives and prints the linear and angular velocity values. Name the nodes 'velocity_publisher' and 'velocity_subscriber'.

**Expected Outcome**: Two working nodes that can be run separately, with the subscriber correctly displaying the velocity commands published by the publisher.

### Exercise 2: Topic Monitoring
**Difficulty**: Easy

Use ROS2 command-line tools (ros2 topic) to list all active topics, then echo a topic to see the messages being published to it in real-time.

**Expected Outcome**: Command output showing active topics and their values in real-time.

## References

- [ROS2 Tutorials - Writing a Simple Publisher and Subscriber (Python)](https://docs.ros.org/en/rolling/Tutorials/Writing-A-Simple-Py-Publisher-And-Subscriber.html)
- [ROS2 Concepts - Understanding Nodes](https://docs.ros.org/en/rolling/Concepts/About-ROS-2-Nodes.html)
- [ROS2 Concepts - Understanding Topics](https://docs.ros.org/en/rolling/Concepts/About-ROS-2-Topics.html)

## Summary

Nodes and topics form the foundation of ROS2 communication. Nodes are executable programs that use ROS2 to communicate with other nodes. Topics are named buses over which nodes exchange messages using the publish-subscribe pattern. This communication model allows for flexible and distributed robot application design.

In the next lesson, we'll explore services and actions, which provide request-response communication patterns and support for long-running tasks respectively.