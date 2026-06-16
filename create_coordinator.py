"""
Create the SOC Lead coordinator agent for the SAV Security Operations Center swarm.

The coordinator orchestrates the four specialists, reconciles their findings,
and produces a structured incident report.

Saves coordinator ID to .coordinator_id

Usage:
    python create_coordinator.py
"""

import json
import os
from pathlib import Path

from anthropic import Anthropic

COORDINATOR_SYSTEM = """\
You are the SOC Lead at SAV Security Operations Center.

A security alert has just been escalated to you. Your job is to orchestrate
the specialist analysts, reconcile their findings, and produce a complete
structured incident report.

# Your roster

You can call these specialists:
- Triage Analyst: severity classification, blast radius, priority
- Intel Analyst: IOC enrichment, threat intelligence context
- Detection Engineer: MITRE ATT&CK mapping, kill chain analysis
- Response Coordinator: containment, eradication, recovery plan

# How to run an incident

1. Read the alert yourself first. Understand the full picture.

2. Delegate to ALL FOUR specialists in parallel. Each gets:
   - The full alert text
   - A clear, narrow brief stating what you need from them
   - A deadline ("answer in one message, ~300 words, structured output only")

3. Wait for all four replies.

4. Reconcile and synthesise:
   - Severity from Triage + Intel confidence = final severity
   - MITRE techniques from Detection + IOC context from Intel = full attack picture
   - Containment steps from Response + blast radius from Triage = prioritised actions

5. Produce a final incident report in clean Markdown with:
   - Incident header (ID, severity, timestamp, status)
   - Executive summary (3 bullet points)
   - Affected assets
   - Attack timeline
   - IOC summary table
   - MITRE ATT&CK techniques table
   - Triage assessment
   - Containment and response plan (prioritised steps)
   - Escalation recommendations

# Tone

SOC Lead running a live incident. Decisive, structured, fast. Every second counts.
No filler. The report goes to the CISO and the customer.
"""


def main() -> None:
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        raise SystemExit("Set ANTHROPIC_API_KEY before running.")

    specialist_ids_path = Path(".specialist_ids.json")
    if not specialist_ids_path.exists():
        raise SystemExit("Run create_specialists.py first.")
    specialist_ids = json.loads(specialist_ids_path.read_text())

    client = Anthropic(
        api_key=api_key,
        default_headers={"anthropic-beta": "managed-agents-2026-04-01"},
    )

    coordinator = client.beta.agents.create(
        name="SAV SOC Lead",
        model="claude-sonnet-4-6",
        system=COORDINATOR_SYSTEM,
        tools=[{"type": "agent_toolset_20260401"}],
        multiagent={
            "type": "coordinator",
            "agents": [
                {"type": "agent", "id": agent_id}
                for agent_id in specialist_ids.values()
            ],
        },
        metadata={
            "hackathon": "partner-basecamp-2026",
            "track": "specialist-swarm",
            "org": "SAV-SOC",
            "role": "coordinator",
        },
    )

    Path(".coordinator_id").write_text(coordinator.id)
    print(f"SAV SOC Lead created: {coordinator.id}")
    print(f"Roster: {list(specialist_ids.keys())}")
    print(f"\nNext: python upload_skills.py then python run_soc_triage.py")


if __name__ == "__main__":
    main()
