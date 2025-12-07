# Data Model: Physical AI & Humanoid Robotics Textbook

## Overview

This document defines the key data models and entities for the Physical AI & Humanoid Robotics textbook project. These entities are derived from the feature specification and represent the core concepts that students will work with.

## Key Entities

### 1. Digital Twin

**Description**: A virtual representation of a humanoid robot that includes kinematic, dynamic, and sensor models for simulation in Isaac Sim or Gazebo.

**Fields**:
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

**Validation Rules**:
- URDF/SDF files must exist at specified paths
- Joint limits must be within physical constraints
- Sensor configurations must be compatible with chosen platform

### 2. Control Loop

**Description**: A feedback system that processes sensor data and generates motor commands to achieve desired robot behaviors (walking, balancing, grasping).

**Fields**:
- `id`: Unique identifier for the control loop
- `name`: Name of the control loop type (walking, balancing, grasping)
- `type`: Control loop category (locomotion, manipulation, stabilization)
- `frequency`: Control frequency in Hz
- `sensor_inputs`: Array of required sensor inputs
- `actuator_outputs`: Array of actuator commands generated
- `control_parameters`: Dictionary of control algorithm parameters
- `safety_limits`: Torque, velocity, and position constraints
- `state_machine`: State transitions for the control loop
- `performance_metrics`: Tracking metrics for loop performance
- `created_at`: Timestamp of creation
- `updated_at`: Timestamp of last modification

**Validation Rules**:
- Control frequency must be within safe operational limits
- Safety limits must not exceed robot capabilities
- Required sensors must be available on the robot

### 3. VLA Pipeline

**Description**: A system that integrates vision, language understanding, and action execution to enable natural language commands to result in robotic actions.

**Fields**:
- `id`: Unique identifier for the VLA pipeline
- `name`: Human-readable name for the pipeline
- `speech_to_text`: Configuration for voice input processing
- `language_model`: LLM configuration (model, parameters, API settings)
- `action_planner`: Planning algorithm configuration
- `vision_system`: Computer vision component configuration
- `action_mapping`: Mapping from high-level commands to robot actions
- `safety_checker`: Safety validation module configuration
- `execution_queue`: Queue for planned action execution
- `error_handling`: Error recovery strategies
- `created_at`: Timestamp of creation
- `updated_at`: Timestamp of last modification

**Validation Rules**:
- Action mappings must correspond to available robot capabilities
- Safety checker must validate all planned actions
- Vision system must be compatible with robot sensors

### 4. Safety Parameters

**Description**: Constraints and limits applied to robot movements and behaviors to prevent damage to the robot or environment.

**Fields**:
- `id`: Unique identifier for the safety configuration
- `name`: Name of the safety configuration
- `torque_limits`: Maximum torque values for each joint
- `velocity_limits`: Maximum velocity values for each joint
- `position_limits`: Position bounds for each joint
- `emergency_stop`: E-Stop configuration and activation methods
- `collision_detection`: Collision detection thresholds and responses
- `behavior_constraints`: High-level behavioral restrictions
- `monitoring_thresholds`: Values that trigger safety alerts
- `recovery_procedures`: Automated recovery procedures
- `created_at`: Timestamp of creation
- `updated_at`: Timestamp of last modification

**Validation Rules**:
- All limits must be within robot's physical capabilities
- Emergency stop must be immediately responsive
- Collision detection must not be disabled

## State Transitions

### Control Loop States
- `INITIALIZING` → `READY`: Control loop is being initialized
- `READY` → `RUNNING`: Control loop is actively executing
- `RUNNING` → `PAUSED`: Control loop is temporarily stopped
- `RUNNING` → `ERROR`: Control loop encountered an error
- `PAUSED` → `RUNNING`: Control loop resumed from pause
- `ERROR` → `READY`: Control loop recovered from error

### VLA Pipeline States
- `IDLE` → `LISTENING`: Awaiting voice command
- `LISTENING` → `PROCESSING`: Processing the voice command
- `PROCESSING` → `PLANNING`: Generating action plan
- `PLANNING` → `VALIDATING`: Validating the action plan
- `VALIDATING` → `EXECUTING`: Executing the planned actions
- `EXECUTING` → `COMPLETED`: Action sequence completed successfully
- `EXECUTING` → `INTERRUPTED`: Action sequence interrupted by safety system

## Relationships

- A Digital Twin can have multiple Control Loops associated with it
- A Control Loop can be part of a VLA Pipeline
- Safety Parameters apply to both Control Loops and VLA Pipelines
- VLA Pipeline uses Digital Twin for simulation testing
