---
description: "Task list template for feature implementation"
---

# Tasks: Phase 1 – Core Todo Functionality

**Input**: Design documents from `/specs/001-core-todo/`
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

- [x] T001 Create project structure per implementation plan
- [x] T002 [P] Initialize Python project with requirements.txt
- [x] T003 [P] Configure linting and formatting tools

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [x] T004 Create TodoItem data model in src/models/todo_item.py
- [x] T005 [P] Create TodoService in src/services/todo_service.py
- [x] T006 Create in-memory storage structure with auto-increment ID counter
- [x] T007 Setup error handling and validation infrastructure
- [x] T008 Configure environment configuration management

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Tasks (Priority: P1) 🎯 MVP

**Goal**: Allow users to create new tasks with title and optional description

**Independent Test**: Can be fully tested by running the application, selecting the add task option, providing a title and description, and verifying that the task appears in the task list with a unique ID and incomplete status.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T010 [P] [US1] Contract test for Add Todo in tests/unit/test_todo_service.py
- [ ] T011 [P] [US1] Integration test for Add Todo flow in tests/integration/test_cli_flow.py

### Implementation for User Story 1

- [x] T012 [P] [US1] Create TodoItem model with validation in src/models/todo_item.py
- [x] T013 [US1] Implement add_task method in src/services/todo_service.py
- [x] T014 [US1] Add unique ID assignment and auto-increment functionality
- [x] T015 [US1] Implement Add Task menu option in src/cli/todo_app.py
- [x] T016 [US1] Add input validation for title (required, non-empty)
- [x] T017 [US1] Add input handling for optional description
- [x] T018 [US1] Add success/error messaging for add operations

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View All Tasks (Priority: P2)

**Goal**: Display all tasks with ID, title, and completion status clearly differentiated

**Independent Test**: Can be fully tested by adding some tasks and then selecting the view tasks option to confirm all tasks are displayed with their ID, title, and completion status clearly indicated.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T019 [P] [US2] Contract test for View Todos in tests/unit/test_todo_service.py
- [ ] T020 [P] [US2] Integration test for View Todos flow in tests/integration/test_cli_flow.py

### Implementation for User Story 2

- [x] T021 [P] [US2] Implement get_all_tasks method in src/services/todo_service.py
- [x] T022 [US2] Implement View Tasks menu option in src/cli/todo_app.py
- [x] T023 [US2] Add display formatting for tasks with ID, title, and completion status
- [x] T024 [US2] Implement clear differentiation between completed/incomplete tasks

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Update Task Details (Priority: P3)

**Goal**: Allow users to modify the title or description of existing tasks by ID

**Independent Test**: Can be fully tested by adding a task, selecting the update task option, providing the task ID and new details, and verifying that the task is updated with the new information.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T025 [P] [US3] Contract test for Update Todo in tests/unit/test_todo_service.py
- [ ] T026 [P] [US3] Integration test for Update Todo flow in tests/integration/test_cli_flow.py

### Implementation for User Story 3

- [x] T027 [P] [US3] Implement update_task method in src/services/todo_service.py
- [x] T028 [US3] Add validation to ensure task exists before updating
- [x] T029 [US3] Implement Update Task menu option in src/cli/todo_app.py
- [x] T030 [US3] Add input handling for new title and description
- [x] T031 [US3] Add error handling for invalid task IDs

**Checkpoint**: At this point, User Stories 1, 2, AND 3 should all work independently

---

## Phase 6: User Story 4 - Delete Tasks (Priority: P4)

**Goal**: Allow users to remove tasks after confirmation

**Independent Test**: Can be fully tested by adding a task, selecting the delete task option, providing the task ID, confirming deletion, and verifying that the task no longer appears in the task list.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [ ] T032 [P] [US4] Contract test for Delete Todo in tests/unit/test_todo_service.py
- [ ] T033 [P] [US4] Integration test for Delete Todo flow in tests/integration/test_cli_flow.py

### Implementation for User Story 4

- [x] T034 [P] [US4] Implement delete_task method in src/services/todo_service.py
- [x] T035 [US4] Add user confirmation prompt before deletion
- [x] T036 [US4] Implement Delete Task menu option in src/cli/todo_app.py
- [x] T037 [US4] Add error handling for invalid task IDs
- [x] T038 [US4] Update in-memory storage to properly remove items and adjust indices

**Checkpoint**: At this point, User Stories 1, 2, 3, AND 4 should all work independently

---

## Phase 7: User Story 5 - Mark Tasks as Complete (Priority: P5)

**Goal**: Allow users to toggle the completion status of tasks by ID

**Independent Test**: Can be fully tested by adding a task, selecting the mark complete option, providing the task ID, and verifying that the task status changes to completed.

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [ ] T039 [P] [US5] Contract test for Toggle Completion in tests/unit/test_todo_service.py
- [ ] T040 [P] [US5] Integration test for Toggle Completion flow in tests/integration/test_cli_flow.py

### Implementation for User Story 5

- [x] T041 [P] [US5] Implement toggle_completion method in src/services/todo_service.py
- [x] T042 [US5] Implement Mark Complete menu option in src/cli/todo_app.py
- [x] T043 [US5] Add status change confirmation messaging
- [x] T044 [US5] Add error handling for invalid task IDs

**Checkpoint**: All user stories should now be independently functional

---

[Add more user story phases as needed, following the same pattern]

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T045 [P] Documentation updates in docs/
- [x] T046 Code cleanup and refactoring
- [x] T047 Performance optimization across all stories
- [x] T048 [P] Additional unit tests (if requested) in tests/unit/
- [x] T049 Security hardening
- [x] T050 Run quickstart.md validation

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
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable
- **User Story 5 (P5)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3/US4 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Contract test for Add Todo in tests/unit/test_todo_service.py"
Task: "Integration test for Add Todo flow in tests/integration/test_cli_flow.py"

# Launch all models for User Story 1 together:
Task: "Create TodoItem model with validation in src/models/todo_item.py"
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
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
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