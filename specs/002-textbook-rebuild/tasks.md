---

description: "Task list for Physical AI & Humanoid Robotics textbook rebuild"
---

# Tasks: Physical AI & Humanoid Robotics Textbook Rebuild

**Input**: Design documents from `/specs/002-textbook-rebuild/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md

**Tests**: Not applicable - this is a documentation project

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Documentation**: `docs/` at repository root
- **Configuration**: `docusaurus.config.ts`, `sidebars.ts`
- **Static Assets**: `static/` directory for images and diagrams

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project preparation and basic structure setup

- [X] T001 Verify current repository structure and documentation files
- [X] T002 [P] Backup existing documentation files to prevent data loss
- [X] T003 Confirm Docusaurus configuration is properly set up
- [X] T004 [P] Verify all existing module files have been identified for update

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T005 Update docusaurus.config.ts to reflect new textbook structure
- [X] T006 Update sidebars.ts to support the required textbook navigation
- [X] T007 [P] Create placeholder files for all missing overview files
- [X] T008 [P] Create placeholder files for all missing week files
- [X] T009 [P] Create placeholder files for all missing module chapter files
- [X] T010 [P] Create placeholder files for all missing module summary files
- [X] T011 [P] Establish content template for consistent textbook structure

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Complete Textbook Structure (Priority: P1) 🎯 MVP

**Goal**: Ensure all required textbook files exist and follow consistent structure to provide a coherent learning path for students

**Independent Test**: Verify that all required weekly and module files exist with no gaps in the progression, and each file follows the Objectives → Theory → Examples → Simulation Steps → Exercises → Summary structure

### Implementation for User Story 1

- [ ] T012 [P] [US1] Create physical-ai-overview.md with textbook structure in docs/physical-ai-overview.md
- [ ] T013 [P] [US1] Create learning-outcomes.md with textbook structure in docs/learning-outcomes.md
- [ ] T014 [P] [US1] Create week-by-week.md with textbook structure in docs/week-by-week.md
- [ ] T015 [P] [US1] Create humanoid-robotics-overview.md with textbook structure in docs/humanoid-robotics-overview.md
- [ ] T016 [P] [US1] Create simulation-overview.md with textbook structure in docs/simulation-overview.md
- [ ] T017 [P] [US1] Create ros2-overview.md with textbook structure in docs/ros2-overview.md
- [ ] T018 [P] [US1] Create gazebo-overview.md with textbook structure in docs/gazebo-overview.md
- [ ] T019 [P] [US1] Create unity-overview.md with textbook structure in docs/unity-overview.md
- [ ] T020 [P] [US1] Create vla-overview.md with textbook structure in docs/vla-overview.md
- [ ] T021 [P] [US1] Create isaac-overview.md with textbook structure in docs/isaac-overview.md
- [ ] T022 [P] [US1] Create references.md with textbook structure in docs/references.md
- [ ] T023 [P] [US1] Create week-01-introduction-to-physical-ai.md with textbook structure in docs/week-01-introduction-to-physical-ai.md
- [ ] T024 [P] [US1] Create week-02-embodied-intelligence.md with textbook structure in docs/week-02-embodied-intelligence.md
- [ ] T025 [P] [US1] Create week-03-ros2-architecture.md with textbook structure in docs/week-03-ros2-architecture.md
- [ ] T026 [P] [US1] Create week-04-ros2-packages-python.md with textbook structure in docs/week-04-ros2-packages-python.md
- [ ] T027 [P] [US1] Create week-05-ros2-actions-services.md with textbook structure in docs/week-05-ros2-actions-services.md
- [ ] T028 [P] [US1] Create week-06-gazebo-setup.md with textbook structure in docs/week-06-gazebo-setup.md
- [ ] T029 [P] [US1] Create week-07-unity-visualization.md with textbook structure in docs/week-07-unity-visualization.md
- [ ] T030 [P] [US1] Create week-08-nvidia-isaac-intro.md with textbook structure in docs/week-08-nvidia-isaac-intro.md
- [ ] T031 [P] [US1] Create week-09-isaac-perception.md with textbook structure in docs/week-09-isaac-perception.md
- [ ] T032 [P] [US1] Create week-10-sim2real-transfer.md with textbook structure in docs/week-10-sim2real-transfer.md
- [ ] T033 [P] [US1] Create week-11-humanoid-kinematics.md with textbook structure in docs/week-11-humanoid-kinematics.md
- [ ] T034 [P] [US1] Create week-12-humanoid-interaction.md with textbook structure in docs/week-12-humanoid-interaction.md
- [ ] T035 [P] [US1] Create week-13-conversational-robotics.md with textbook structure in docs/week-13-conversational-robotics.md
- [ ] T036 [P] [US1] Create module-1-chapter-1-basics.md with textbook structure in docs/module-1-chapter-1-basics.md
- [ ] T037 [P] [US1] Create module-1-chapter-2-nodes-topics-services.md with textbook structure in docs/module-1-chapter-2-nodes-topics-services.md
- [ ] T038 [P] [US1] Create module-1-chapter-3-urdf-for-humanoids.md with textbook structure in docs/module-1-chapter-3-urdf-for-humanoids.md
- [ ] T039 [P] [US1] Create module-1-chapter-4-ros2-python-integration.md with textbook structure in docs/module-1-chapter-4-ros2-python-integration.md
- [ ] T040 [P] [US1] Create module-1-summary.md with textbook structure in docs/module-1-summary.md
- [ ] T041 [P] [US1] Create module-2-chapter-1-gazebo-physics.md with textbook structure in docs/module-2-chapter-1-gazebo-physics.md
- [ ] T042 [P] [US1] Create module-2-chapter-2-environment-building.md with textbook structure in docs/module-2-chapter-2-environment-building.md
- [ ] T043 [P] [US1] Create module-2-chapter-3-sensor-simulation.md with textbook structure in docs/module-2-chapter-3-sensor-simulation.md
- [ ] T044 [P] [US1] Create module-2-chapter-4-unity-high-fidelity.md with textbook structure in docs/module-2-chapter-4-unity-high-fidelity.md
- [ ] T045 [P] [US1] Create module-2-summary.md with textbook structure in docs/module-2-summary.md
- [ ] T046 [P] [US1] Create module-3-chapter-1-isaac-sim.md with textbook structure in docs/module-3-chapter-1-isaac-sim.md
- [ ] T047 [P] [US1] Create module-3-chapter-2-isaac-ros.md with textbook structure in docs/module-3-chapter-2-isaac-ros.md
- [ ] T048 [P] [US1] Create module-3-chapter-3-navigation-nav2.md with textbook structure in docs/module-3-chapter-3-navigation-nav2.md
- [ ] T049 [P] [US1] Create module-3-chapter-4-perception-ai.md with textbook structure in docs/module-3-chapter-4-perception-ai.md
- [ ] T050 [P] [US1] Create module-3-summary.md with textbook structure in docs/module-3-summary.md
- [ ] T051 [P] [US1] Create module-4-chapter-1-voice-to-action.md with textbook structure in docs/module-4-chapter-1-voice-to-action.md
- [ ] T052 [P] [US1] Create module-4-chapter-2-cognitive-planning-llms.md with textbook structure in docs/module-4-chapter-2-cognitive-planning-llms.md
- [ ] T053 [P] [US1] Create module-4-chapter-3-multimodal-control.md with textbook structure in docs/module-4-chapter-3-multimodal-control.md
- [ ] T054 [P] [US1] Create module-4-chapter-4-humanoid-capstone.md with textbook structure in docs/module-4-chapter-4-humanoid-capstone.md
- [ ] T055 [P] [US1] Create module-4-summary.md with textbook structure in docs/module-4-summary.md

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Access to Learning Content (Priority: P2)

**Goal**: Ensure textbook content includes detailed theory, practical examples, and hands-on exercises for effective teaching and learning

**Independent Test**: Verify textbook chapters contain comprehensive theory sections, practical examples with code samples (ROS2 Python, Isaac), and meaningful exercises that provide theoretical background and examples needed to complete exercises

### Implementation for User Story 2

- [X] T056 [P] [US2] Update existing about.md to follow textbook structure in docs/about.md
- [X] T057 [P] [US2] Update existing syllabus.md to follow textbook structure in docs/syllabus.md
- [X] T058 [P] [US2] Update existing intro.md to follow textbook structure in docs/intro.md
- [X] T059 [P] [US2] Add comprehensive theory to syllabus.md in docs/syllabus.md
- [X] T060 [P] [US2] Add practical examples to intro.md in docs/intro.md
- [X] T061 [P] [US2] Add exercises to about.md in docs/about.md
- [X] T062 [P] [US2] Update module-1-ros2.md with detailed theory and examples in docs/module-1-ros2.md
- [X] T063 [P] [US2] Update module-1-exercises.md with meaningful exercises in docs/module-1-exercises.md
- [X] T064 [P] [US2] Update module-2-gazebo-unity.md with detailed theory and examples in docs/module-2-gazebo-unity.md
- [X] T065 [P] [US2] Update module-2-exercises.md with meaningful exercises in docs/module-2-exercises.md
- [X] T066 [P] [US2] Update module-3-nvidia-isaac.md with detailed theory and examples in docs/module-3-nvidia-isaac.md
- [X] T067 [P] [US2] Update module-3-exercises.md with meaningful exercises in docs/module-3-exercises.md
- [X] T068 [P] [US2] Update module-4-vla.md with detailed theory and examples in docs/module-4-vla.md
- [X] T069 [P] [US2] Update module-4-exercises.md with meaningful exercises in docs/module-4-exercises.md
- [X] T070 [P] [US2] Update capstone-project.md with detailed theory and exercises in docs/capstone-project.md
- [X] T071 [P] [US2] Update hardware-requirements-isaac.md with comprehensive content in docs/hardware-requirements-isaac.md
- [X] T072 [P] [US2] Update hardware-requirements-ros2.md with comprehensive content in docs/hardware-requirements-ros2.md
- [X] T073 [P] [US2] Update hardware-requirements-simulation.md with comprehensive content in docs/hardware-requirements-simulation.md
- [X] T074 [P] [US2] Update hardware-requirements-vla.md with comprehensive content in docs/hardware-requirements-vla.md
- [X] T075 [P] [US2] Update capstone-exercise-autonomous-humanoid.md with meaningful exercises in docs/capstone-exercise-autonomous-humanoid.md
- [X] T076 [P] [US2] Update capstone-lesson-integration.md with detailed theory in docs/capstone-lesson-integration.md
- [X] T077 [P] [US2] Update lesson-template.md to serve as a reference template in docs/lesson-template.md
- [X] T078 [P] [US2] Add ROS2 Python code samples to module-1-ros2.md in docs/module-1-ros2.md
- [X] T079 [P] [US2] Add Isaac code samples to module-3-nvidia-isaac.md in docs/module-3-nvidia-isaac.md
- [X] T080 [P] [US2] Add ROS2 Python code samples to module-1-exercises.md in docs/module-1-exercises.md
- [X] T081 [P] [US2] Add Isaac code samples to module-3-exercises.md in docs/module-3-exercises.md
- [X] T082 [P] [US2] Add practical examples to each week file (01-13) focusing on surface learning content
- [X] T083 [P] [US2] Add exercises to each module summary file (01-04) in docs/module-1-summary.md, docs/module-2-summary.md, docs/module-3-summary.md, docs/module-4-summary.md

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Rich Content with Visuals and Code Samples (Priority: P3)

**Goal**: Enhance textbook content with diagrams (mermaid), code samples (ROS2 Python, Isaac), and tables for better understanding of complex concepts

**Independent Test**: Verify textbook files contain appropriate diagrams (mermaid), ROS2 Python and Isaac code samples, and relevant tables that enhance comprehension of abstract concepts

### Implementation for User Story 3

- [ ] T084 [P] [US3] Add mermaid diagrams to physical-ai-overview.md in docs/physical-ai-overview.md
- [ ] T085 [P] [US3] Add mermaid diagrams to ros2-overview.md in docs/ros2-overview.md
- [ ] T086 [P] [US3] Add mermaid diagrams to simulation-overview.md in docs/simulation-overview.md
- [ ] T087 [P] [US3] Add mermaid diagrams to isaac-overview.md in docs/isaac-overview.md
- [ ] T088 [P] [US3] Add mermaid diagrams to vla-overview.md in docs/vla-overview.md
- [ ] T089 [P] [US3] Add tables comparing different approaches to learning-outcomes.md in docs/learning-outcomes.md
- [ ] T090 [P] [US3] Add tables comparing different simulation tools to simulation-overview.md in docs/simulation-overview.md
- [ ] T091 [P] [US3] Add ROS2 Python code samples to week files (01-06) covering ROS2 concepts
- [ ] T092 [P] [US3] Add Isaac code samples to week files (08-09) covering Isaac concepts
- [ ] T093 [P] [US3] Add ROS2 Python code samples to week-07-unity-visualization.md in docs/week-07-unity-visualization.md
- [ ] T094 [P] [US3] Add simulation examples with code to week-06-gazebo-setup.md in docs/week-06-gazebo-setup.md
- [ ] T095 [P] [US3] Add VLA code examples to week-13-conversational-robotics.md in docs/week-13-conversational-robotics.md
- [ ] T096 [P] [US3] Add mermaid diagrams to each module chapter (1-4) showing system architecture
- [ ] T097 [P] [US3] Add tables comparing different approaches to each module summary file
- [ ] T098 [P] [US3] Add hardware specification tables to hardware-requirements files
- [ ] T099 [P] [US3] Add simulation architecture diagrams to capstone-project.md in docs/capstone-project.md
- [ ] T100 [P] [US3] Add mermaid workflow diagrams to capstone-exercise-autonomous-humanoid.md in docs/capstone-exercise-autonomous-humanoid.md
- [ ] T101 [P] [US3] Add code samples to capstone-lesson-integration.md in docs/capstone-lesson-integration.md
- [ ] T102 [P] [US3] Add tables comparing module approaches to week-by-week.md in docs/week-by-week.md
- [ ] T103 [P] [US3] Add reference diagrams to references.md in docs/references.md
- [ ] T104 [P] [US3] Add humanoid kinematics diagrams to week-11-humanoid-kinematics.md in docs/week-11-humanoid-kinematics.md
- [ ] T105 [P] [US3] Add multimodal architecture diagrams to module-4-chapter-3-multimodal-control.md in docs/module-4-chapter-3-multimodal-control.md

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T106 [P] Update sidebar navigation to reflect final textbook structure in sidebars.ts
- [ ] T107 [P] Validate internal links across all week files
- [ ] T108 [P] Validate internal links across all module files
- [ ] T109 [P] Verify consistent learning progression across week files
- [ ] T110 [P] Verify consistent learning progression across module files
- [ ] T111 [P] Check for and remove any placeholder text or duplication
- [ ] T112 [P] Ensure all code samples follow Physical AI & Humanoid Robotics constitution
- [ ] T113 [P] Validate all exercises have appropriate difficulty ratings
- [ ] T114 [P] Ensure all content aligns with Physical AI & Humanoid Robotics constitution
- [ ] T115 [P] Cross-reference content between related week and module files
- [ ] T116 [P] Final review of all content for accuracy and completeness
- [ ] T117 [P] Run Docusaurus build to validate all content renders correctly

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All content creation tasks within a user story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all overview file creation tasks for User Story 1 together:
Task: "Create physical-ai-overview.md with textbook structure in docs/physical-ai-overview.md"
Task: "Create learning-outcomes.md with textbook structure in docs/learning-outcomes.md"
Task: "Create week-by-week.md with textbook structure in docs/week-by-week.md"

# Launch all week file creation tasks for User Story 1 together:
Task: "Create week-01-introduction-to-physical-ai.md with textbook structure in docs/week-01-introduction-to-physical-ai.md"
Task: "Create week-02-embodied-intelligence.md with textbook structure in docs/week-02-embodied-intelligence.md"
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
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [US1], [US2], [US3] labels map tasks to specific user stories for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence