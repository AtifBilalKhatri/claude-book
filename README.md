# Physical AI & Humanoid Robotics Textbook

This repository contains the educational materials for a graduate-level textbook on Physical AI and Humanoid Robotics. The textbook covers creating digital twins, implementing ROS 2 control loops, developing voice-to-action pipelines, and deploying to NVIDIA Jetson hardware.

## Table of Contents
- [Overview](#overview)
- [Prerequisites](#prerequisites)
- [Setup](#setup)
- [Modules](#modules)
- [Labs](#labs)
- [Simulation](#simulation)
- [Deployment](#deployment)
- [Contributing](#contributing)

## Overview

This textbook provides hands-on experience with:
- Creating digital twins for humanoid robots using Isaac Sim and Gazebo
- Implementing ROS 2 control loops for walking, balancing, and grasping
- Developing vision-language-action (VLA) pipelines with voice commands
- Deploying simulation-trained models to NVIDIA Jetson Orin Nano hardware

## Prerequisites

- Ubuntu 22.04 LTS
- NVIDIA GPU (RTX 3080 or better recommended for Isaac Sim)
- 32GB+ RAM
- 500GB+ free disk space
- Internet access for package downloads

## Setup

1. Install ROS 2 Humble Hawksbill
2. Set up NVIDIA Isaac Sim environment
3. Configure Gazebo simulation environment
4. Install Python 3.10+ with required packages
5. Set up Docusaurus documentation site

For detailed setup instructions, see the [Quickstart Guide](specs/001-physical-ai-textbook/quickstart.md).

## Modules

The textbook is organized into modules covering different aspects of humanoid robotics:

- **Digital Twin**: Creating virtual representations of humanoid robots
- **ROS Control**: Implementing control loops for robot behaviors
- **VLA Pipeline**: Voice-to-action systems with vision and language
- **Safety**: Safety parameters and constraints for robot operation
- **Deployment**: Transferring models from simulation to real hardware

## Labs

Practical lab exercises for hands-on learning:
- Basic robot control
- Walking and balancing
- Object grasping
- Voice command processing
- Hardware deployment

## Simulation

The textbook supports both Isaac Sim and Gazebo simulation environments for testing and validation.

## Deployment

Instructions for deploying trained models to NVIDIA Jetson Orin Nano 8GB hardware with safety considerations.

## Contributing

For contributions to this textbook, please follow the guidelines in the contributing documentation.

---
*Created for graduate students and researchers in robotics and AI*