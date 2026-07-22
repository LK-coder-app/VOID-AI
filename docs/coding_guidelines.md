# VOID Coding Guidelines

## General Principles

- Write clean code before writing clever code.
- Every module should have a single responsibility.
- Avoid duplicated code.
- Prefer composition over inheritance.
- Keep functions small and readable.

---

## Folder Rules

Every folder should represent one subsystem.

No random utility files.

Every file must have a clear purpose.

---

## Naming

Classes:
PascalCase

Functions:
snake_case

Variables:
snake_case

Constants:
UPPER_CASE

---

## Documentation

Every public class should have a docstring.

Every important function should explain

- Purpose
- Parameters
- Return value

---

## Architecture Rules

Business logic should never exist inside API routes.

Routes call services.

Services call the Brain.

Brain decides what happens.

Providers only communicate with LLMs.

Tools should never call providers directly.

---

## AI Philosophy

VOID should think before answering.

Never send raw user input directly to the LLM.

Future pipeline

User

↓

Brain

↓

Context

↓

Planner

↓

Reasoner

↓

Memory

↓

Tools

↓

LLM

↓

Response

---

## Project Rule

Quality is always more important than speed.

Every subsystem must be extensible.

Avoid shortcuts that create technical debt.