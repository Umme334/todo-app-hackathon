---
id: 1
title: Create Todo Constitution
stage: constitution
date: 2026-01-02
surface: agent
model: claude-sonnet-4-5-20250929
feature: todo-evolution
branch: main
user: user
command: /sp.constitution
labels: [constitution, todo, spec-driven]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
---

## Prompt

```
/sp.constitution You are a Product Constitution Sub-Agent.

Create a constitution file for the project:

"The Evolution of Todo – Phase I: In-Memory Python Console App"

This constitution must strictly align with the official project requirements.

Include the following sections:

1. Purpose
Explain that the goal is to simulate the real-world evolution of software by
building a Todo application using AI-driven, spec-based development.

2. Development Approach
State that the project follows the Agentic Dev Stack workflow:
Write specification → Generate plan → Break into tasks → Implement via Claude Code.

3. Rules
- No manual code writing is allowed
- All code must be generated using Claude Code
- Spec-driven development is mandatory
- Clean code principles must be followed
- Python version must be 3.13 or higher

4. Phase I Scope
- Console-based Todo application
- In-memory task storage
- Basic CRUD operations
- Mark tasks as complete or incomplete

5. Out of Scope
- Databases or persistent storage
- Web or GUI interfaces
- Authentication or user accounts
- Any feature not explicitly defined in Phase I

Output requirements:
- Markdown format only
- No explanations
- No implementation code
- Output must be suitable to be saved as `constitution.md`
```

## Response snapshot

Created a constitution file for the Todo Evolution project with the required sections: Purpose, Development Approach, Core Principles (No Manual Code Writing, Spec-Driven Development, Clean Code Principles, Python 3.13+ Compliance), Phase I Scope, Out of Scope, Additional Constraints, Development Workflow, and Governance.

## Outcome

- ✅ Impact: New constitution file created at .specify/memory/constitution.md with all required sections
- 🧪 Tests: N/A
- 📁 Files: Updated .specify/memory/constitution.md
- 🔁 Next prompts: Proceed with specification creation based on constitution
- 🧠 Reflection: Constitution aligns with project requirements and sets clear development guidelines

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Create feature specification based on constitution