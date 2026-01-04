---
title: Module 1 Chapter 3 - URDF for Humanoids
description: Creating Unified Robot Description Format files for humanoid robots
tags: [urdf, robot-modeling, humanoid, kinematics, simulation]
---

## Objectives
- Understand URDF (Unified Robot Description Format) for robot modeling
- Create URDF files for complex humanoid robots
- Implement kinematic chains and joint constraints

## Theory
URDF (Unified Robot Description Format) is an XML-based format for representing robot models in ROS. For humanoid robots, which often have many degrees of freedom and complex kinematic structures, URDF provides a standardized way to describe the robot's physical and kinematic properties.

URDF elements for humanoid robots include:
- Links: Rigid parts of the robot (torso, limbs, head)
- Joints: Connections between links (revolute, continuous, prismatic, etc.)
- Visual: How the robot appears in simulation and visualization
- Collision: Collision properties for physics simulation
- Inertial: Mass, center of mass, and inertia tensor for dynamics
- Transmissions: Mapping between simulated and real actuators

For humanoids specifically, URDF must handle:
- Complex kinematic chains (legs, arms, spine)
- Multiple end effectors (hands, feet)
- Human-like joint limits and ranges
- Balance and center of mass considerations
- Integration with control systems

Key URDF concepts for humanoids:
- Kinematic tree structure: Each link has one parent, allowing multiple children
- Joint types: Revolute for rotational joints, continuous for unrestricted rotation
- Materials and colors for visualization
- Meshes for accurate visual representation
- Safety controllers with position, velocity, and effort limits

URDF extensions like xacro simplify complex humanoid models by allowing:
- Macros and templates to avoid repetition
- Mathematical expressions in parameters
- File inclusion for modular design
- Conditional blocks for different configurations

## Examples
### Basic Humanoid Link Definition
```xml
<link name="torso">
  <inertial>
    <mass value="10.0" />
    <origin xyz="0 0 0.2" rpy="0 0 0" />
    <inertia ixx="0.1" ixy="0.0" ixz="0.0" iyy="0.1" iyz="0.0" izz="0.1" />
  </inertial>
  <visual>
    <origin xyz="0 0 0.2" rpy="0 0 0" />
    <geometry>
      <mesh filename="package://my_humanoid/meshes/torso.dae" />
    </geometry>
    <material name="gray">
      <color rgba="0.5 0.5 0.5 1.0" />
    </material>
  </visual>
  <collision>
    <origin xyz="0 0 0.2" rpy="0 0 0" />
    <geometry>
      <box size="0.2 0.2 0.4" />
    </geometry>
  </collision>
</link>
```

### Joint Definition for Humanoid Arm
```xml
<joint name="shoulder_pitch" type="revolute">
  <parent link="torso" />
  <child link="upper_arm" />
  <origin xyz="0.0 0.15 0.4" rpy="0 0 0" />
  <axis xyz="1 0 0" />
  <limit lower="-1.57" upper="1.57" effort="100" velocity="3.0" />
</joint>
```

### Xacro for Humanoid Symmetry
```xml
<!-- Define a macro for arms that can be instantiated for left and right -->
<xacro:macro name="arm" params="side">
  <link name="${side}_upper_arm">
    <!-- arm link definition -->
  </link>
  <joint name="${side}_shoulder" type="revolute">
    <!-- joint definition -->
  </joint>
</xacro:macro>

<xacro:arm side="left" />
<xacro:arm side="right" />
```

## Simulation Steps
1. Analyze your humanoid robot's physical structure and degrees of freedom
2. Create a kinematic tree representing the robot's structure
3. Define links with appropriate inertial, visual, and collision properties
4. Define joints with correct types, limits, and transforms
5. Validate URDF with `check_urdf` tool
6. Test in RViz for visualization
7. Simulate in Gazebo for physics validation
8. Verify kinematic properties with robot state publisher

## Exercises
1. Create URDF for a simple humanoid with 12+ joints
2. Implement a kinematic chain for one arm with 7 DOF
3. Validate your URDF using ROS2 tools
4. Visualize your robot in RViz and simulate in Gazebo

## Summary
URDF is fundamental for representing humanoid robots in ROS2, enabling simulation, visualization, and control. Understanding how to properly model complex humanoid kinematics with URDF is essential for all downstream applications in robotics.