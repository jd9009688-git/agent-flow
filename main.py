"""Agent Flow Demo — Multi-Agent Collaborative Workflow Showcase.

Demonstrates long-chain reasoning with multi-agent orchestration,
three-tier memory management, and dependency-aware parallel execution.
"""

import sys
import random
from agent_flow.orchestrator import run_workflow

random.seed(42)

DEMOS = [
    (
        "Build a production-ready REST API service with authentication, "
        "rate limiting, comprehensive testing, security audit, and auto-generated docs — "
        "full CI/CD pipeline from zero to deployable artifact.",
        "high",
    ),
    (
        "Analyze and harden a Python codebase: static analysis, "
        "vulnerability scanning, data-flow taint tracking, threat modeling, "
        "auto-patch generation, and security audit report.",
        "high",
    ),
    (
        "Research, design, and implement an AI-powered recommendation engine "
        "with multi-source data fusion, real-time inference pipeline, "
        "A/B evaluation framework, and iterative optimization loop.",
        "high",
    ),
]


def main() -> None:
    print("=" * 72)
    print("  Agent Flow — Multi-Agent Collaborative Workflow Framework")
    print("  Demonstrating: Planner → Executor → Memory → Orchestrator")
    print("  Target Platform: Xiaomi MiMo API (long-context, high-throughput)")
    print("=" * 72)
    print()

    total_all_demos = 0

    for i, (goal, complexity) in enumerate(DEMOS, 1):
        print(f"\n{'=' * 72}")
        print(f"  DEMO {i}/{len(DEMOS)}")
        print(f"{'=' * 72}\n")

        results, plan, memory = run_workflow(goal, complexity)
        total_all_demos += sum(r.tokens_used for r in results)

    print("\n" + "=" * 72)
    print(f"  ALL DEMOS COMPLETE")
    print(f"  Total tokens across {len(DEMOS)} workflows: {total_all_demos:,}")
    print(f"  Estimated daily equivalent (10 runs): {total_all_demos * 10:,} tokens")
    print(f"  Estimated monthly equivalent (300 runs): {total_all_demos * 300:,} tokens")
    print(f"  Recommended Plan: MiMo MAX (16B Credits / month)")
    print("=" * 72)


if __name__ == "__main__":
    main()
