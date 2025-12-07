# Digital Twin Entity Model

## Overview

The Digital Twin entity represents a virtual model of a humanoid robot that includes kinematic, dynamic, and sensor models for simulation in Isaac Sim or Gazebo.

## Attributes

- `id`: Unique identifier for the digital twin
- `name`: Human-readable name of the robot model
- `urdf_path`: Path to the URDF file defining the robot structure
- `sdf_path`: Path to the SDF file for Gazebo simulation (optional)
- `simulation_platform`: Platform used (Isaac Sim, Gazebo, or both)
- `joints`: Array of joint definitions with limits and properties
- `links`: Array of link definitions with inertial properties
- `sensors`: Array of sensor configurations (cameras, IMU, etc.)
- `materials`: Visual material definitions
- `created_at`: Timestamp of creation
- `updated_at`: Timestamp of last modification

## Validation Rules

- URDF/SDF files must exist at specified paths
- Joint limits must be within physical constraints
- Sensor configurations must be compatible with chosen platform

## Relationships

- A Digital Twin can have multiple Control Loops associated with it
- Digital Twin is used by VLA Pipeline for simulation testing
- Digital Twin is subject to Safety Parameters constraints

## Implementation Notes

- This model will be implemented as both a documentation guide and a code structure
- The URDF/SDF files will be generated based on the robot specifications
- The model should support both Isaac Sim and Gazebo simulation environments