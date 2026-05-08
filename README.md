# Agent Flow — Multi-Agent Collaborative Workflow Framework

A production-grade multi-agent orchestration framework demonstrating
**Planner → Executor → Memory → Orchestrator** patterns with
dependency-aware parallel execution and three-tier context management.

## Architecture

```
User Goal → Planner (task decomposition)
                ↓
         Orchestrator (dependency resolution)
                ↓
    ┌───────────┼───────────┐
    ↓           ↓           ↓
Executor-1  Executor-2  Executor-N  (parallel agents)
    ↓           ↓           ↓
    └───────────┼───────────┘
                ↓
         Memory Store (short-term / long-term / summary)
                ↓
         Final Report + Metrics
```

## Key Features

- **Multi-Agent Planning**: Automatic task decomposition with dependency graphs
- **Dependency-Aware Execution**: Parallel execution of independent steps
- **Three-Tier Memory**: Short-term, long-term, and compressed summaries
- **Token-Aware**: Estimates and tracks per-step token consumption
- **Extensible Agents**: 15+ agent types (Analyzer, Architect, Coder, Tester, Security, etc.)

## Quick Start

```bash
pip install -r requirements.txt
python main.py
```

## Target Use Case

Designed for long-chain reasoning workloads on high-capacity LLM APIs
(Xiaomi MiMo, Claude, GPT). Typical single workflow consumes 80K-150K tokens
across 7-10 agent steps with multi-turn interactions.

## Project Structure

```
agent-flow/
├── agent_flow/
│   ├── __init__.py      # Package metadata
│   ├── planner.py       # Task decomposition & planning
│   ├── executor.py      # Step execution with thought chains
│   ├── memory.py        # Three-tier context management
│   └── orchestrator.py  # Multi-agent coordination
├── main.py              # Demo entry point (3 complex workflows)
├── requirements.txt     # Dependencies (rich)
├── output.txt           # Expected execution output
└── README.md
```
