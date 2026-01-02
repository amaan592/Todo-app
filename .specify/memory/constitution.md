<!-- SYNC IMPACT REPORT:
Version change: N/A → 1.0.0
Modified principles: N/A (new constitution)
Added sections: All sections added as per requirements
Removed sections: N/A
Templates requiring updates:
  - .specify/templates/plan-template.md: ✅ updated
  - .specify/templates/spec-template.md: ✅ updated
  - .specify/templates/tasks-template.md: ✅ updated
  - .specify/templates/commands/*.md: ✅ updated
  - README.md: ⚠ pending
Follow-up TODOs: None
-->

# Todo In-Memory Console Application Constitution

## Core Principles

### I. In-Memory Data Management
All data must exist only in memory during runtime; no external storage, databases, or file persistence beyond runtime is permitted. The application must maintain task data in memory using data structures like lists or dictionaries, ensuring complete data loss upon application termination.

### II. CLI-First Interface
The application must be a terminal-based command-line interface with clean, user-friendly commands. All input/output must follow standard CLI patterns: commands via arguments → text output to stdout, errors to stderr, with clear feedback for every operation.

### III. Task Management Core (NON-NEGOTIABLE)
The application must support the complete task lifecycle: Add Task (with title and description), View All Tasks with status labels (Pending/Completed), Update existing tasks, Delete tasks, and Mark Complete/Incomplete. Each operation must have predictable behavior with accurate status tracking.

### IV. Minimal Technical Stack
Technology stack is strictly limited to Python 3.13+ with UV package manager on WSL-2 Windows systems. No UI frameworks, chatbot features, server components, or additional external dependencies beyond core Python libraries are permitted.

### V. Clean Architecture
The application must follow minimal, efficient design with clear separation of concerns between CLI interface, business logic, and data management. Code must be testable, maintainable, and follow professional engineering practices.

### VI. Professional Documentation
All development must be tracked via Spec-Kit Plus files with professional and concise language using engineering-focused terminology. No casual writing or emojis are permitted in code, documentation, or commit messages.

## Scope & Boundaries

The application includes: Add Task (title + description), View All Tasks with status labels (Pending/Completed), Update existing tasks, Delete tasks, Mark Complete/Incomplete. The application excludes: Databases (no Postgres, Mongo, JSON, or file-saving), UI frameworks, chatbot or server features, any persistence beyond runtime, external APIs, or advanced features beyond core task management.

## Development Workflow

All development must follow Spec-Driven Development methodology using Claude Code and Spec-Kit Plus. Each feature must have corresponding specification, plan, and testable tasks before implementation. Code changes must be small, testable, and reference code precisely. All user inputs must be recorded as Prompt History Records (PHRs) for traceability and learning.

## Governance

This constitution defines the authoritative rules for all future specification, planning, tasks, and implementation. Any feature violating this constitution must not be approved. Amendments require explicit documentation of changes, approval from project stakeholders, and migration plan for existing artifacts. All pull requests and code reviews must verify compliance with these principles. The constitution supersedes all other development practices and guidelines.

**Version**: 1.0.0 | **Ratified**: 2026-01-02 | **Last Amended**: 2026-01-02