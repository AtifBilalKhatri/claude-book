# ROS 2 Node Communication Patterns

## Overview

This document outlines the fundamental communication patterns used in ROS 2 for humanoid robotics applications. These patterns form the basis for implementing control loops, sensor processing, and actuator commands.

## Communication Types

### 1. Topics (Publish/Subscribe)

**Purpose**: Unidirectional data streaming between nodes

**Use Cases**:
- Sensor data publishing (camera images, IMU data, joint states)
- Robot state broadcasting
- Diagnostic information

**Implementation**:
- Publishers send messages continuously
- Subscribers receive messages asynchronously
- Quality of Service (QoS) settings for reliability

**Example Pattern**:
```
Sensor Node (Publisher) → Data Processing Node (Subscriber)
```

### 2. Services (Request/Response)

**Purpose**: Synchronous request-response interactions

**Use Cases**:
- Configuration changes
- Calibration procedures
- Action initiation
- Parameter queries

**Implementation**:
- Client sends request and waits for response
- Server processes request and returns result
- Blocking or non-blocking implementations

**Example Pattern**:
```
Controller Node (Client) → Calibration Node (Service Server)
```

### 3. Actions

**Purpose**: Long-running tasks with feedback and status

**Use Cases**:
- Navigation goals
- Manipulation tasks
- Walking sequences
- Grasping operations

**Implementation**:
- Goal: Request for long-running task
- Feedback: Continuous updates during execution
- Result: Final outcome of the task

**Example Pattern**:
```
High-level Planner (Action Client) → Motion Controller (Action Server)
```

## Node Architecture Patterns

### 1. Publisher-Subscriber Pattern

**Description**: Nodes publish data to topics that other nodes subscribe to

**Implementation**:
- Sensor nodes publish data
- Processing nodes subscribe and process
- Multiple subscribers can listen to one publisher

### 2. Client-Server Pattern

**Description**: Nodes request services from specialized server nodes

**Implementation**:
- Service providers offer specific functionality
- Service clients request specific operations

### 3. Master-Worker Pattern

**Description**: One master node coordinates multiple worker nodes

**Implementation**:
- Master node distributes tasks
- Worker nodes execute specific functions
- Master collects results

## Safety and Reliability Considerations

### 1. Quality of Service (QoS)

**Reliability**: Ensure message delivery
- Reliable: All messages delivered
- Best effort: Messages may be dropped

**Durability**: Persistence of messages
- Volatile: Messages for current subscribers only
- Transient local: Messages stored for late joiners

**History**: How many messages to store
- Keep last: Store N most recent messages
- Keep all: Store all messages (use carefully)

### 2. Deadlines and Lifespan

- Set appropriate deadlines for time-sensitive data
- Configure lifespan for message expiration
- Implement timeout handling for services

### 3. Message Validation

- Validate incoming messages before processing
- Implement bounds checking for sensor data
- Verify message integrity and source

## Implementation Guidelines

### 1. Node Lifecycle

- Initialize with proper parameter validation
- Implement clean shutdown procedures
- Handle errors gracefully
- Log important events for debugging

### 2. Threading Model

- Use appropriate executor types
- Separate callback groups for different concerns
- Avoid blocking operations in callbacks
- Consider real-time constraints

### 3. Parameter Management

- Use ROS parameters for configuration
- Validate parameter values at runtime
- Provide reasonable defaults
- Allow dynamic reconfiguration

## Best Practices

1. **Naming Conventions**: Use consistent, descriptive names for topics, services, and actions
2. **Message Types**: Use standard message types when possible, create custom types when necessary
3. **Error Handling**: Implement comprehensive error handling and recovery mechanisms
4. **Testing**: Create unit tests for individual nodes and integration tests for communication patterns
5. **Documentation**: Document all interfaces and expected message formats
6. **Performance**: Monitor communication performance and optimize as needed

## Safety Integration

Communication patterns must include:
- Emergency stop message handling
- Safety parameter validation
- Redundant communication paths for critical systems
- Timeout mechanisms for safety-critical communications