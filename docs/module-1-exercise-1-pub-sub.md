---
title: Exercise 1.1 - Basic Publisher/Subscriber
sidebar_position: 7
---

# Exercise 1.1: Basic Publisher/Subscriber

## Objective

Implement a simple publisher/subscriber pair that demonstrates the fundamental communication pattern in ROS2. This exercise will help solidify your understanding of creating nodes that communicate via topics.

## Prerequisites

- Completed Lessons 1.1-1.4 of Module 1
- ROS2 environment properly set up
- Basic Python programming knowledge

## Problem Statement

Create a publisher node that publishes messages to a topic called "robot_status" containing information about a robot's state (name, battery level, current task). Create a subscriber node that listens to this topic and logs the received messages to the console.

## Requirements

1. The publisher node should:
   - Publish messages at 1 Hz (once per second)
   - Publish a message with the robot's name, battery percentage, and current task
   - Use the String message type or create a custom message type containing the required fields

2. The subscriber node should:
   - Subscribe to the "robot_status" topic
   - Log received messages to the console with a timestamp
   - Include error handling for connection issues

3. Both nodes should:
   - Have appropriate names ("robot_status_publisher" and "robot_status_subscriber")
   - Include proper ROS2 node lifecycle management
   - Follow ROS2 naming conventions

## Example Implementation

### Publisher Node

```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import String
import random

class RobotStatusPublisher(Node):

    def __init__(self):
        super().__init__('robot_status_publisher')
        self.publisher_ = self.create_publisher(String, 'robot_status', 10)
        timer_period = 1.0  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.robot_states = ['charging', 'navigating', 'performing_task', 'idle', 'docking']
        
    def timer_callback(self):
        msg = String()
        
        # Create a status message with random values
        robot_name = 'DeliveryRobot_01'
        battery_level = random.randint(10, 100)
        current_task = random.choice(self.robot_states)
        
        status_msg = f'{robot_name}: Battery: {battery_level}%, Current Task: {current_task}'
        msg.data = status_msg
        
        self.publisher_.publish(msg)
        self.get_logger().info(f'Publishing: "{status_msg}"')

def main(args=None):
    rclpy.init(args=args)
    robot_status_publisher = RobotStatusPublisher()
    
    try:
        rclpy.spin(robot_status_publisher)
    except KeyboardInterrupt:
        pass
    finally:
        robot_status_publisher.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
```

### Subscriber Node

```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from datetime import datetime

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
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.get_logger().info(f'[{current_time}] Received status: "{msg.data}"')

def main(args=None):
    rclpy.init(args=args)
    robot_status_subscriber = RobotStatusSubscriber()
    
    try:
        rclpy.spin(robot_status_subscriber)
    except KeyboardInterrupt:
        pass
    finally:
        robot_status_subscriber.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
```

## Testing

1. Launch the publisher node in one terminal:
   ```bash
   ros2 run your_package robot_status_publisher
   ```

2. Launch the subscriber node in another terminal:
   ```bash
   ros2 run your_package robot_status_subscriber
   ```

3. Verify that messages are being published and received correctly.

## Expected Output

The subscriber should log messages like:
```
[INFO] [1699123456.789] [robot_status_subscriber]: [2023-11-04 10:30:56] Received status: "DeliveryRobot_01: Battery: 78%, Current Task: navigating"
```

## Extensions (Optional)

1. Create a custom message type for the robot status instead of using String
2. Add a third node that aggregates status from multiple robots
3. Implement a service server that can change the robot's current task when called

## Solution Verification

- Publisher sends messages at 1 Hz
- Subscriber receives and logs messages
- Messages contain robot name, battery level, and current task
- Both nodes handle shutdown gracefully