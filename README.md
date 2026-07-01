# SEN312 Lab 1: Smart Exam Hall Agent

**Course:** SEN312 — AI and Expert Systems
**Institution:** Veritas University, Abuja — Department of Software Engineering
**Lab:** Building an Agentic AI

---

## Overview

This project implements an autonomous **Smart Exam Hall Agent** that uses a **Perception → Reason → Act** loop to monitor and optimise conditions inside an examination hall. The agent perceives four environmental variables and takes corrective actions to keep a student performance score above 0.75 throughout an exam session.

Two reasoning engines are implemented and compared:

- **Rule-Based Agent** — forward-chaining IF-THEN production rules with noise-first priority (no API key needed)
- **LLM-Driven Agent** — uses OpenAI GPT as an adaptive reasoning engine

---

## What Makes This Different from a Study Room Agent

| Feature | Study Room Agent | Exam Hall Agent |
| --- | --- | --- |
| Domain | Individual study session | Formal examination |
| Monitored variables | 3 (temp, light, noise) | **4 (temp, light, noise, humidity)** |
| Ideal temperature | 20–24°C | **18–22°C** (cooler aids exam alertness) |
| Ideal light | 400–600 lux | **500–700 lux** (brighter for reading papers) |
| Noise threshold | 45 dB | **35 dB** (strict exam silence) |
| Noise penalty weight | Equal weight | **35% weight** (highest — silence is non-negotiable) |
| Extension action | PLAY_FOCUS_MUSIC | **PAUSE_EXAM_CLOCK** |
| Score formula | Simple average | **Weighted average** (noise 35%, temp 25%, humidity 20%, light 20%) |

---

## Project Structure

```
├── environment.py       # Exam hall state, 4 variables, 9 actions, weighted score
├── agent_core.py        # Abstract ExamHallAgent with PA loop
├── rule_based_agent.py  # RuleBasedExamAgent: noise > temp > humidity > light
├── llm_agent.py         # LLMExamAgent using OpenAI GPT
├── evaluate_agents.py   # 5-run evaluation harness with comparison table
├── requirements.txt
├── .env.example
└── CLAUDE.md
```

---

## Setup

```powershell
# Create and activate virtual environment
uv venv
.venv\Scripts\activate

# Install dependencies
uv pip install -r requirements.txt

# Configure API key
copy .env.example .env
# Open .env and replace sk-your-key-here with your actual key
```

---

## Running

```powershell
# Rule-based agent only (no API key needed)
python rule_based_agent.py

# LLM agent only
python llm_agent.py

# Full evaluation — both agents, 5 runs each, comparison table
python evaluate_agents.py
```

---

## Architecture

```
ExamHallEnvironment           ← 4-variable state + 9 actions + weighted performance score
        │
        └── ExamHallAgent (base)
                │   perceive() → reason() → act() → evaluate()
                │
                ├── RuleBasedExamAgent   noise → temp → humidity → light → clock → NO_OP
                └── LLMExamAgent         GPT prompt with exam-specific context
```

**Performance score** uses a weighted average reflecting exam priorities:

| Variable | Ideal Range | Weight |
| --- | --- | --- |
| Noise | ≤ 35 dB | **35%** |
| Temperature | 18–22°C | 25% |
| Humidity | 40–60% | 20% |
| Light | 500–700 lux | 20% |

**Extension task:** `PAUSE_EXAM_CLOCK` fires when performance drops critically below 0.45 and the clock is not already paused — protecting students from time loss while conditions are being corrected.

---

## Key Findings

*(To be completed after running `evaluate_agents.py`)*

---

## Lab Deliverables

- [x] `environment.py` — 4-variable exam hall with `PAUSE_EXAM_CLOCK` extension
- [x] `agent_core.py` — abstract base agent with PA loop
- [x] `rule_based_agent.py` — noise-first rule-based reasoning engine
- [x] `llm_agent.py` — LLM-driven reasoning engine
- [x] `evaluate_agents.py` — comparative evaluation harness
- [ ] Lab report (500 words)
