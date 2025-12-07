---
id: 1
title: Update Constitution
stage: constitution
date: 2025-12-07
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: User
command: /sp.constitution
labels: [constitution,spec-kit-plus,physical-ai,robotics]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
 - none
---

## Prompt

```text
# /sp.constitution

## Project
Textbook: **Physical AI & Humanoid Robotics** using Spec-Kit Plus + Claude Code, deployed via Docusaurus → GitHub Pages.

---

## Core Principles
- Embodied AI focus (robots acting in physical world).
- Technical fe operation.

- GitHub Pages must build cleanly via Docusaurus; all code examples compile on Ubuntu 22.04.

---

## Development Workflow
| Stage | Tool | Output |
|---|---|---|
| Spec | Spec-Kit Plus | /sp.book, /sp.modules |
| Code | Claude Code | ROS/Isaac scripts |
| Deploy | Docusaurus | Public documentation |
| Review | Academic + Robotics QA | Accuracy + reproducibility |

---

## Revision Policy
- Version-controlled edits only via PR review.
- Safety-critical chapters require dual approval (simulation + control).

---

## Final Capstoneaccuracy: ROS 2, Gazebo, Isaac, URDF/SDF compliance.
- Reproducibility: every pipeline must include install steps, commands, and troubleshooting.
- Safety: mandatory E-Stop, torque/velocity limits, sensor safety.

---

## Standards
- Citation format: APA 7.
- Sources: ≥ 50% peer-reviewed robotics/AI papers.
- Style: graduate-level clarity, technical tone.
- Hardware specs must match vendor documentation (NVIDIA, Unitree, Intel RealSense).
- ROS 2 / Isaac APIs must remain within SDK support boundaries.

---

## Constraints
- Total length: ≥ 25,000 words, multi-module structure.
- Required modules:
  1. ROS 2 Nervous System
  2. Digital Twin (Gazebo/Unity/Isaac)
  3. AI Perception & Navigation (Isaac + Nav2)
  4. Vision-Language-Action (VLA)
  5. Capstone: Full humanoid command → plan → navigate → manipulate.

---

## Success Criteria
- Student must deploy:
  - ROS 2 control + locomotion + manipulation.
  - Gazebo/Isaac simulation with sensors.
  - Voice → plan → action pipeline (Whisper + LLM pla Requirement
Robot must:
1. Receive voice command
2. Generate plan
3. Navigate + avoid obstacles
4. Identify target visually
5. Grasp/manipulate object autonomously (Sim → Jetson → Robot).

---

## Signatures
| Name | Role |
|---|---|
| Lead Author | Physical AI Textbook |
| Robotics Reviewer | ROS/Isaac Validation |
| Academic Chair | Compliance |
```

## Response snapshot

Created a new constitution file for the Physical AI & Humanoid Robotics textbook project. The constitution includes core principles focused on embodied AI, technical feasibility, reproducibility & safety, academic standards, hardware & API compliance, and module structure. It also defines success criteria, development workflow, and governance policies. The constitution was created based on the user's specifications with version 1.0.0, ratified on 2025-12-07.

## Outcome

- ✅ Impact: New constitution file created at .specify/memory/constitution.md with project-specific principles for the Physical AI & Humanoid Robotics textbook
- 🧪 Tests: none
- 📁 Files: Updated .specify/memory/constitution.md with specific content for robotics textbook project
- 🔁 Next prompts: None needed - constitution is complete
- 🧠 Reflection: The constitution now properly defines the core principles and governance for the robotics textbook project

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): Not applicable
- Prompt variant (if applicable): Not applicable
- Next experiment (smallest change to try): Not applicable