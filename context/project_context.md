# VOID - Project Context

## Project Name
VOID

## Vision

VOID is a next-generation personal AI operating system inspired by JARVIS.

Unlike traditional chatbots, VOID is designed as an intelligent assistant capable of reasoning, planning, remembering, using tools, interacting with devices, browsing the internet, controlling applications, and assisting the user across multiple platforms.

The architecture is designed to support future expansion without major redesigns.

---

## Long-Term Goals

- Personal AI Assistant
- Desktop Automation
- Voice Interaction
- Vision (Camera & Screen Understanding)
- Browser Automation
- Plugin Ecosystem
- Long-Term Memory
- Multi-Agent Collaboration
- Local + Cloud LLM Support
- Mobile/Desktop/Web Clients

---

## Technology Stack

### Frontend
- Flutter

### Backend
- FastAPI

### AI
- OpenAI API
- Google Gemini API
- Future Local Models

### Language
- Python
- Dart

---

## Current Architecture

Frontend (Flutter)

↓

FastAPI Backend

↓

AI Brain

↓

Planner

↓

Reasoner

↓

Memory

↓

Tool Dispatcher

↓

LLM Provider

---

## Current Status

Sprint 1 Completed

Backend Foundation:
Completed

Multi-Provider LLM:
Completed

Brain Modules:
Folder Structure Created

Memory:
Not Implemented

Voice:
Not Started

Automation:
Not Started

Vision:
Not Started

Plugins:
Not Started

---

## Development Philosophy

VOID is built using modular architecture.

Every subsystem should be independent.

No feature should directly depend on another feature unless necessary.

Every new capability must plug into the Brain rather than bypassing it.