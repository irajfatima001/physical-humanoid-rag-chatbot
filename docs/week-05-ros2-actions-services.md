---
title: Week 5 - ROS2 Actions and Services
description: Implementing advanced ROS2 communication patterns
tags: [ros2, actions, services, communication]
---

## Objectives
- Understand and implement ROS2 services for request/response communication
- Learn about ROS2 actions for goal-oriented tasks with feedback
- Compare use cases for topics, services, and actions

## Theory
ROS2 provides three primary communication patterns that serve different purposes in robot systems:

**Services** enable request/response communication where a client sends a request to a service server and waits for a response. This pattern is synchronous and suitable for operations that have a clear beginning and end with a specific result.

**Actions** are designed for long-running tasks that require:
- Goal specification
- Continuous feedback during execution
- Preemption/cancellation capability
- Result reporting upon completion

Action communication involves three message types:
- Goal: Specifies what the action should do
- Feedback: Provides ongoing status during execution
- Result: Reports the final outcome of the action

Actions are ideal for navigation tasks, manipulation sequences, or any operation that takes a significant amount of time and requires monitoring.

**Topics** provide unidirectional, asynchronous communication for streaming data like sensor readings or robot states.

The choice between communication patterns depends on:
- Response requirements (immediate vs. eventual)
- Execution duration (instant vs. long-running)
- Need for feedback or cancellation
- Synchronization requirements

## Examples
### Service Implementation
```python
# Service definition (in srv/MyService.srv)
string request_data
---
string response_data

# Service server
class MyServiceServer(Node):
    def __init__(self):
        super().__init__('my_service_server')
        self.srv = self.create_service(MyService, 'my_service', self.service_callback)

    def service_callback(self, request, response):
        # Process request and fill response
        self.get_logger().info(f'Received: {request.request_data}')
        response.response_data = f'Echo: {request.request_data}'
        return response
```

### Action Implementation
```python
# Action definition (in action/MyAction.action)
string goal_data
---
string result_data
---
float32 feedback_progress

# Action server (simplified)
class MyActionServer(Node):
    def __init__(self):
        super().__init__('my_action_server')
        self._action_server = ActionServer(
            self,
            MyAction,
            'my_action',
            execute_callback=self.execute_callback)

    def execute_callback(self, goal_handle):
        # Execute long-running task with feedback
        feedback_msg = MyAction.Feedback()
        result = MyAction.Result()

        # Perform action with periodic feedback
        for progress in range(0, 101, 10):
            feedback_msg.feedback_progress = float(progress)
            goal_handle.publish_feedback(feedback_msg)
            time.sleep(1)  # Simulate work

        result.result_data = "Action completed"
        goal_handle.succeed()
        return result
```

### Surface Learning Examples (Week Focus)
- Simple service to change robot operating mode (manual/auto)
- Action server for robot to move to a specific location with progress feedback
- Service to request robot battery level information
- Action for robot to patrol a predefined path with periodic updates
- Service to set robot's maximum speed parameter
- Action for robot to perform a cleaning routine with status updates
- Service to request robot's current position
- Action for robot to dock at charging station with progress feedback
- Service to pause/resume robot operations

## Simulation Steps
1. Define custom service and action message types
2. Implement service server and client nodes
3. Create action server and client nodes
4. Test service communication with various request/response scenarios
5. Implement a long-running action with feedback and cancellation
6. Validate all communication patterns in simulation
7. Compare performance and use cases of each communication pattern

## Exercises
1. Create a service that performs a calculation or data transformation
2. Implement an action for a robot navigation task with feedback
3. Design a scenario where all three communication patterns (topic, service, action) are needed together
4. Evaluate when to use each communication pattern based on performance requirements

## Summary
ROS2 services and actions provide important communication patterns beyond simple topic-based publishing. Services are ideal for request/response operations, while actions excel at managing long-running tasks with feedback. Understanding when and how to use each pattern is crucial for building efficient and responsive robot systems.