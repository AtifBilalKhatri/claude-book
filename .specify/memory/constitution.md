<!--
Sync Impact Report:
Version change: N/A → 1.0.0
List of modified principles: N/A (new constitution for robotics textbook)
Added sections: All principles and sections for Physical AI & Humanoid Robotics textbook
Removed sections: N/A
Templates requiring updates: ⚠ pending - .specify/templates/plan-template.md, .specify/templates/spec-template.md, .specify/templates/tasks-template.md
Follow-up TODOs: None
-->
# Physical AI & Humanoid Robotics Textbook Constitution

## Core Principles

### Embodied AI Focus
Focus on robots acting in the physical world with technical feasibility as a core requirement.

### Technical Feasibility
All code examples must compile on Ubuntu 22.04 and GitHub Pages must build cleanly via Docusaurus.

### Reproducibility & Safety
Every pipeline must include install steps, commands, and troubleshooting; mandatory E-Stop, torque/velocity limits, sensor safety.

### Academic Standards
Citation format: APA 7; Sources: ≥ 50% peer-reviewed robotics/AI papers; Style: graduate-level clarity, technical tone.

### Hardware & API Compliance
Hardware specs must match vendor documentation (NVIDIA, Unitree, Intel RealSense); ROS 2 / Isaac APIs must remain within SDK support boundaries.

### Module Structure
Required modules: 1) ROS 2 Nervous System, 2) Digital Twin (Gazebo/Unity/Isaac), 3) AI Perception & Navigation (Isaac + Nav2), 4) Vision-Language-Action (VLA), 5) Capstone: Full humanoid command → plan → navigate → manipulate.

## Success Criteria
Students must deploy ROS 2 control + locomotion + manipulation, Gazebo/Isaac simulation with sensors, Voice → plan → action pipeline (Whisper + LLM plan); Robot must receive voice command, generate plan, navigate + avoid obstacles, identify target visually, grasp/manipulate object autonomously (Sim → Jetson → Robot).

## Development Workflow
Spec-Kit Plus for specifications, Claude Code for ROS/Isaac scripts, Docusaurus for public documentation, Academic + Robotics QA for accuracy + reproducibility.

## Governance
Version-controlled edits only via PR review; Safety-critical chapters require dual approval (simulation + control); ROS 2, Gazebo, Isaac, URDF/SDF compliance required.

**Version**: 1.0.0 | **Ratified**: 2025-12-07 | **Last Amended**: 2025-12-07