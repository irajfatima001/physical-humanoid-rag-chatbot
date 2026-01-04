# Tasks: Physical AI & Humanoid Robotics Textbook

**Input**: Design documents from `/specs/001-textbook-spec/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

<!--
  ============================================================================
  IMPORTANT: The tasks below are SAMPLE TASKS for illustration purposes only.

  The /sp.tasks command MUST replace these with actual tasks based on:
  - User stories from spec.md (with their priorities P1, P2, P3...)
  - Feature requirements from plan.md
  - Entities from data-model.md
  - Endpoints from contracts/

  Tasks MUST be organized by user story so each story can be:
  - Implemented independently
  - Tested independently
  - Delivered as an MVP increment

  DO NOT keep these sample tasks in the generated tasks.md file.
  ============================================================================
-->

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create new Docusaurus project with name "physical-ai-textbook" in repository root
- [ ] T002 Initialize Git repository with proper .gitignore for Node.js/Docusaurus project
- [ ] T003 [P] Install required dependencies: docusaurus, react, react-dom, @docusaurus/module-type-aliases, @docusaurus/types
- [ ] T004 [P] Create basic folder structure: /docs, /static, /src/pages
- [ ] T005 Configure repository for GitHub Pages deployment in package.json

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [X] T006 Configure docusaurus.config.ts with site metadata, theme settings, and plugin configuration
- [X] T007 [P] Set up sidebar navigation structure in sidebars.ts to accommodate 4 modules
- [X] T008 Create static assets folder structure: /static/img, /static/diagrams, /static/videos
- [X] T009 Create template for lesson structure in /docs/lesson-template.md
- [X] T010 Set up basic page templates in /src/pages/ for home, about, and syllabus
- [X] T011 Configure build and deployment scripts in package.json

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Master ROS2 and Create Robotic Nervous System (Priority: P1) 🎯 MVP

**Goal**: Student learns and applies ROS2 concepts to understand the "nervous system" of robots, including understanding nodes, topics, services, actions, and parameters that allow different parts of a robot to communicate.

**Independent Test**: Student can create a basic ROS2 workspace with publisher and subscriber nodes that communicate sensor data between components.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

- [ ] T012 [P] [US1] Create content validation script to check ROS2 module completeness
- [ ] T013 [P] [US1] Develop link verification script for all ROS2-related references

### Implementation for User Story 1

- [X] T014 [P] [US1] Create Module 1 stub: /docs/module-1-ros2.md
- [X] T015 [P] [US1] Create Lesson 1.1: ROS2 Introduction in /docs/module-1-lesson-1-ros2-intro.md
- [X] T016 [P] [US1] Create Lesson 1.2: Nodes and Topics in /docs/module-1-lesson-2-nodes-topics.md
- [X] T017 [P] [US1] Create Lesson 1.3: Services and Actions in /docs/module-1-lesson-3-services-actions.md
- [X] T018 [P] [US1] Create Lesson 1.4: Parameters and Launch Files in /docs/module-1-lesson-4-parameters-launch.md
- [ ] T019 [US1] Add basic ROS2 example code to Lessons 1.1-1.4
- [X] T020 [US1] Create Exercise 1.1: Basic Publisher/Subscriber in /docs/module-1-exercise-1-pub-sub.md
- [X] T021 [US1] Create Exercise 1.2: Service Integration in /docs/module-1-exercise-2-service.md
- [ ] T022 [US1] Add references to peer-reviewed ROS2 papers in /docs/module-1-references.md
- [ ] T023 [US1] Add diagrams for ROS2 architecture to /static/diagrams/ros2-architecture.png
- [ ] T024 [US1] Integrate ROS2 content into sidebar navigation
- [ ] T025 [US1] Add hardware component information for ROS2 in /docs/hardware-requirements-ros2.md

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Develop Digital Twin with Gazebo & Unity (Priority: P2)

**Goal**: Student creates accurate digital twin simulations using Gazebo and Unity to represent real-world robots, including modeling physical properties, sensors, and behaviors.

**Independent Test**: Student can create a simulated robot model that accurately reflects the kinematics and physics of a real robot platform, with sensors producing realistic data.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T026 [P] [US2] Create simulation content validation script for Gazebo/Unity modules
- [ ] T027 [P] [US2] Develop physics accuracy verification for digital twin examples

### Implementation for User Story 2

- [ ] T028 [P] [US2] Create Module 2 stub: /docs/module-2-gazebo-unity.md
- [ ] T029 [P] [US2] Create Lesson 2.1: Introduction to Digital Twins in /docs/module-2-lesson-1-digital-twins-intro.md
- [ ] T030 [P] [US2] Create Lesson 2.2: Gazebo Environment Setup in /docs/module-2-lesson-2-gazebo-setup.md
- [ ] T031 [P] [US2] Create Lesson 2.3: Unity Environment Setup in /docs/module-2-lesson-3-unity-setup.md
- [ ] T032 [P] [US2] Create Lesson 2.4: Robot Modeling in Simulation in /docs/module-2-lesson-4-robot-modeling.md
- [ ] T033 [P] [US2] Create Lesson 2.5: Sensor Simulation in /docs/module-2-lesson-5-sensor-simulation.md
- [ ] T034 [US2] Add Gazebo and Unity example code to Lessons 2.1-2.5
- [ ] T035 [US2] Create Exercise 2.1: Basic Robot in Gazebo in /docs/module-2-exercise-1-basic-robot-gazebo.md
- [ ] T036 [US2] Create Exercise 2.2: Basic Robot in Unity in /docs/module-2-exercise-2-basic-robot-unity.md
- [ ] T037 [US2] Create Exercise 2.3: Sensor Integration in Simulation in /docs/module-2-exercise-3-sensor-integration.md
- [ ] T038 [US2] Add references to peer-reviewed simulation papers in /docs/module-2-references.md
- [ ] T039 [US2] Add diagrams for digital twin architecture to /static/diagrams/digital-twin-architecture.png
- [ ] T040 [US2] Integrate Gazebo/Unity content into sidebar navigation
- [ ] T041 [US2] Add hardware component information for simulation in /docs/hardware-requirements-simulation.md

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Implement AI-Robot Brain with NVIDIA Isaac (Priority: P3)

**Goal**: Student designs and implements AI perception, planning, and control algorithms using NVIDIA Isaac platform, integrating perception systems with decision-making and action execution.

**Independent Test**: Student can implement a complete perception-to-action pipeline using Isaac tools that allows a simulated robot to perceive its environment and execute appropriate actions based on that perception.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T042 [P] [US3] Create Isaac content validation script for AI-robot brain module
- [ ] T043 [P] [US3] Develop perception accuracy verification for Isaac examples

### Implementation for User Story 3

- [ ] T044 [P] [US3] Create Module 3 stub: /docs/module-3-nvidia-isaac.md
- [ ] T045 [P] [US3] Create Lesson 3.1: Introduction to NVIDIA Isaac in /docs/module-3-lesson-1-isaac-intro.md
- [ ] T046 [P] [US3] Create Lesson 3.2: Isaac ROS Integration in /docs/module-3-lesson-2-isaac-ros.md
- [ ] T047 [P] [US3] Create Lesson 3.3: Perception Algorithms in Isaac in /docs/module-3-lesson-3-perception-algorithms.md
- [ ] T048 [P] [US3] Create Lesson 3.4: Planning and Navigation in Isaac in /docs/module-3-lesson-4-planning-navigation.md
- [ ] T049 [P] [US3] Create Lesson 3.5: Control Systems in Isaac in /docs/module-3-lesson-5-control-systems.md
- [ ] T050 [US3] Add Isaac example code to Lessons 3.1-3.5
- [ ] T051 [US3] Create Exercise 3.1: Object Detection with Isaac in /docs/module-3-exercise-1-object-detection.md
- [ ] T052 [US3] Create Exercise 3.2: Path Planning with Isaac in /docs/module-3-exercise-2-path-planning.md
- [ ] T053 [US3] Create Exercise 3.3: Complete Perception-to-Action Pipeline in /docs/module-3-exercise-3-perception-to-action.md
- [ ] T054 [US3] Add references to peer-reviewed Isaac papers in /docs/module-3-references.md
- [ ] T055 [US3] Add diagrams for Isaac architecture to /static/diagrams/isaac-architecture.png
- [ ] T056 [US3] Integrate Isaac content into sidebar navigation
- [ ] T057 [US3] Add hardware component information for Isaac in /docs/hardware-requirements-isaac.md

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - Integrate Vision-Language-Action for Conversational AI (Priority: P4)

**Goal**: Student connects language understanding with visual perception and physical action, creating embodied conversational agents with grounded understanding that can execute commands given in natural language.

**Independent Test**: Student can create a system that accepts voice commands, processes them to understand intent, recognizes relevant objects in the environment, and executes appropriate physical actions.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [ ] T058 [P] [US4] Create VLA content validation script for vision-language-action module
- [ ] T059 [P] [US4] Develop language understanding accuracy verification for VLA examples

### Implementation for User Story 4

- [ ] T060 [P] [US4] Create Module 4 stub: /docs/module-4-vla.md
- [ ] T061 [P] [US4] Create Lesson 4.1: Introduction to Vision-Language-Action Systems in /docs/module-4-lesson-1-vla-intro.md
- [ ] T062 [P] [US4] Create Lesson 4.2: Language Understanding Integration in /docs/module-4-lesson-2-language-understanding.md
- [ ] T063 [P] [US4] Create Lesson 4.3: Visual Perception Integration in /docs/module-4-lesson-3-visual-perception.md
- [ ] T064 [P] [US4] Create Lesson 4.4: Action Execution Systems in /docs/module-4-lesson-4-action-execution.md
- [ ] T065 [P] [US4] Create Lesson 4.5: Multi-Modal Integration in /docs/module-4-lesson-5-multi-modal-integration.md
- [ ] T066 [US4] Add VLA example code to Lessons 4.1-4.5
- [ ] T067 [US4] Create Exercise 4.1: Basic Voice Command Processing in /docs/module-4-exercise-1-voice-command.md
- [ ] T068 [US4] Create Exercise 4.2: Object Recognition with Voice Command in /docs/module-4-exercise-2-object-recognition-voice.md
- [ ] T069 [US4] Create Exercise 4.3: Complete VLA System Implementation in /docs/module-4-exercise-3-complete-vla-system.md
- [ ] T070 [US4] Add references to peer-reviewed VLA papers in /docs/module-4-references.md
- [ ] T071 [US4] Add diagrams for VLA system architecture to /static/diagrams/vla-architecture.png
- [ ] T072 [US4] Integrate VLA content into sidebar navigation
- [ ] T073 [US4] Add hardware component information for VLA systems in /docs/hardware-requirements-vla.md

**Checkpoint**: All user stories should now be independently functional

---

## Phase 7: Capstone Integration

**Goal**: Demonstrate an autonomous humanoid robot completing multi-step tasks in simulation, integrating concepts from all four modules.

- [ ] T074 [P] Create capstone project stub: /docs/capstone-project.md
- [ ] T075 Create capstone lesson: Multi-module integration in /docs/capstone-lesson-integration.md
- [ ] T076 Create capstone exercise: Autonomous humanoid simulation in /docs/capstone-exercise-autonomous-humanoid.md
- [ ] T077 Integrate capstone content into sidebar navigation
- [ ] T078 Validate all capstone requirements against success criteria SC-005

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T079 [P] Content accuracy review across all modules for hardware constraints compliance
- [ ] T080 [P] Technical accuracy verification with ROS2, Gazebo, Isaac, and Unity experts
- [ ] T081 [P] Academic rigor validation to ensure content meets graduate-level standards
- [ ] T082 [P] References verification to ensure 50%+ are peer-reviewed (per FR-009)
- [ ] T083 [P] Word count verification to ensure content remains within 5000-7000 range (per FR-007)
- [ ] T084 [P] Navigation and search functionality testing across all modules
- [ ] T085 [P] Mobile responsiveness verification for all content
- [ ] T086 [P] Cross-module link validation
- [ ] T087 Build the complete textbook site with `npm run build`
- [ ] T088 Deploy textbook site to production environment
- [ ] T089 Final verification of online textbook functionality

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3 → P4)
- **Capstone (Phase 7)**: Depends on all user stories completion
- **Polish (Final Phase)**: Depends on all desired user stories and capstone being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable
- **Capstone**: Depends on all user stories being complete

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Lessons before exercises
- Core concepts before advanced topics
- Individual components before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All lessons within a user story marked [P] can run in parallel
- All exercises within a user story can be developed in parallel after lessons are complete

---

## Parallel Example: User Story 1

```bash
# Launch all lessons for User Story 1 together:
T015 [P] [US1] Create Lesson 1.1: ROS2 Introduction in /docs/module-1-lesson-1-ros2-intro.md
T016 [P] [US1] Create Lesson 1.2: Nodes and Topics in /docs/module-1-lesson-2-nodes-topics.md
T017 [P] [US1] Create Lesson 1.3: Services and Actions in /docs/module-1-lesson-3-services-actions.md
T018 [P] [US1] Create Lesson 1.4: Parameters and Launch Files in /docs/module-1-lesson-4-parameters-launch.md
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add Capstone → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence