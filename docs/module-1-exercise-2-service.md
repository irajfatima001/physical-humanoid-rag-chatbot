---
title: Exercise 1.2 - Service Integration
sidebar_position: 8
---

# Exercise 1.2: Service Integration

## Objective

Implement a service server and client that work together to provide a calculation service. This exercise will help solidify your understanding of creating nodes that communicate via services in ROS2.

## Prerequisites

- Completed Lessons 1.1-1.4 of Module 1
- Understanding of ROS2 services (Lesson 1.3)
- ROS2 environment properly set up
- Basic Python programming knowledge

## Problem Statement

Create a service that performs mathematical operations on two numbers. The service should accept two numbers and an operation type (add, subtract, multiply, divide) and return the calculated result. Implement both the service server and client nodes.

## Requirements

1. The service server should:
   - Implement a custom service definition that takes two numbers, an operation type, and returns the result
   - Handle all four basic mathematical operations (add, subtract, multiply, divide)
   - Include error handling for invalid operations or division by zero
   - Log service requests and responses

2. The service client should:
   - Accept user input or command-line arguments for the two numbers and operation
   - Call the service with the requested parameters
   - Display the result to the user
   - Handle service communication errors

3. Both nodes should:
   - Have appropriate names ("math_service_server" and "math_service_client")
   - Include proper ROS2 node lifecycle management
   - Follow ROS2 naming conventions

## Service Definition

Create a service definition file called `MathOperation.srv`:

```
float64 a
float64 b
string operation  # add, subtract, multiply, divide
---
float64 result
bool success
string message
```

## Example Implementation

### Service Server

```python
from your_package.srv import MathOperation
import rclpy
from rclpy.node import Node

class MathServiceServer(Node):

    def __init__(self):
        super().__init__('math_service_server')
        self.srv = self.create_service(
            MathOperation, 
            'math_operation', 
            self.handle_math_request
        )
        self.get_logger().info('Math service server is ready.')

    def handle_math_request(self, request, response):
        self.get_logger().info(
            f'Request received: {request.a} {request.operation} {request.b}'
        )
        
        # Perform the requested operation
        if request.operation == 'add':
            response.result = request.a + request.b
        elif request.operation == 'subtract':
            response.result = request.a - request.b
        elif request.operation == 'multiply':
            response.result = request.a * request.b
        elif request.operation == 'divide':
            if request.b == 0:
                response.success = False
                response.message = 'Error: Division by zero'
                return response
            response.result = request.a / request.b
        else:
            response.success = False
            response.message = f'Error: Unknown operation "{request.operation}"'
            return response
        
        response.success = True
        response.message = f'Success: {request.a} {request.operation} {request.b} = {response.result}'
        self.get_logger().info(f'Response: {response.message}')
        
        return response

def main(args=None):
    rclpy.init(args=args)
    math_service_server = MathServiceServer()
    
    try:
        rclpy.spin(math_service_server)
    except KeyboardInterrupt:
        pass
    finally:
        math_service_server.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
```

### Service Client

```python
from your_package.srv import MathOperation
import rclpy
from rclpy.node import Node

class MathServiceClient(Node):

    def __init__(self):
        super().__init__('math_service_client')
        self.cli = self.create_client(MathOperation, 'math_operation')
        
        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Service not available, waiting again...')
        
        self.req = MathOperation.Request()

    def send_request(self, a, b, operation):
        self.req.a = a
        self.req.b = b
        self.req.operation = operation
        
        self.future = self.cli.call_async(self.req)
        return self.future

def main(args=None):
    rclpy.init(args=args)
    math_client = MathServiceClient()
    
    # Example usage: calculate 10.0 divided by 2.0
    future = math_client.send_request(10.0, 2.0, 'divide')
    
    try:
        rclpy.spin_until_future_complete(math_client, future)
        response = future.result()
        
        if response.success:
            print(f'Result: {response.message}')
        else:
            print(f'Error: {response.message}')
            
    except Exception as e:
        print(f'Service call failed: {e}')
    finally:
        math_client.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
```

## Testing

1. Launch the service server in one terminal:
   ```bash
   ros2 run your_package math_service_server
   ```

2. Run the service client in another terminal:
   ```bash
   ros2 run your_package math_service_client
   ```

3. Verify that service calls are successful and return correct results.

## Expected Output

The service client should output:
```
Result: Success: 10.0 divide 2.0 = 5.0
```

## Extensions (Optional)

1. Add more complex mathematical operations (power, square root, etc.)
2. Create multiple service definitions for different types of calculations
3. Implement a calculator node that can perform chained calculations using services

## Solution Verification

- Service server handles all four operations (add, subtract, multiply, divide)
- Service properly handles division by zero error
- Service client can call the service and receive responses
- Both nodes handle shutdown gracefully
- Service communication is successful