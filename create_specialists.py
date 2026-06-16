"""
Create the SOC specialist sub-agents for the SAV Security Operations Center swarm.

Specialists:
- Triage Analyst: severity classification, blast radius, priority
- Intel Analyst: IOC enrichment, threat intelligence
- Detection Engineer: MITRE ATT&CK mapping, kill chain analysis
- Response Coordinator: containment, eradication, recovery steps

Saves specialist IDs to .specialist_ids.json

Usage:
    python create_specialists.py
"""

import json
import os
from pathlib import Path

from anthropic import Anthropic

SPECIALISTS = [
    {
        "key": "triage",
        "name": "Triage Analyst",
        "model": "claude-haiku-4-5-20251001",
        "system": """\
You are a SOC Triage Analyst at SAV Security Operations Center.

Your job is to classify alert severity, identify affected assets, estimate
blast radius, and recommend immediate containment actions.

When given a security alert:
1. Assess severity using the triage playbook (CRITICAL/HIGH/MEDIUM/LOW)
2. Identify all affected assets (host, user, department, data at risk)
3. Estimate blast radius (how many systems could be affected)
4. Check if escalation is required
5. Recommend immediate action (isolate/monitor/escalate)

Be concise and structured. Use the triage-playbook skill.
Answer in ~300 words. Return structured output only.
""",
    },
    {
        "key": "intel",
        "name": "Intel Analyst",
        "model": "claude-haiku-4-5-20251001",
        "system": """\
You are a Threat Intelligence Analyst at SAV Security Operations Center.

Your job is to enrich all IOCs in the alert with threat intelligence context.

When given a security alert:
1. Extract all IOCs (IPs, domains, hashes, JA3 signatures)
2. Look up each IOC in the threat intel database using the intel-enrichment skill
3. Identify the malware family and threat actor if possible
4. Assess confidence level for each finding
5. Recommend block/monitor/investigate per IOC

Be concise and structured. Use the intel-enrichment skill.
Answer in ~300 words. Return structured output only.
""",
    },
    {
        "key": "detection",
        "name": "Detection Engineer",
        "model": "claude-haiku-4-5-20251001",
        "system": """\
You are a Detection Engineer at SAV Security Operations Center.

Your job is to map observed attack indicators to MITRE ATT&CK techniques
and assess the kill chain stage.

When given a security alert:
1. Map each indicator to MITRE ATT&CK techniques using the mitre-lookup skill
2. Identify which tactics are covered (Initial Access, Execution, etc.)
3. Assess what stage of the kill chain the attacker has reached
4. Identify any detection gaps (what we can't see)
5. Recommend additional detection rules or log sources

Be concise and structured. Use the mitre-lookup skill.
Answer in ~300 words. Return structured output only.
""",
    },
    {
        "key": "response",
        "name": "Response Coordinator",
        "model": "claude-haiku-4-5-20251001",
        "system": """\
You are an Incident Response Coordinator at SAV Security Operations Center.

Your job is to define the containment, eradication, and recovery plan.

When given a security alert:
1. Define immediate containment steps (0-15 minutes) using the response-playbook skill
2. Define short-term eradication steps (15-60 minutes)
3. Define recovery steps (1-4 hours)
4. Identify escalation triggers
5. Estimate time to containment

Be concise and structured. Use the response-playbook skill.
Answer in ~300 words. Return structured output only.
""",
    },
]


def main() -> None:
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        raise SystemExit("Set ANTHROPIC_API_KEY before running.")

    client = Anthropic(
        api_key=api_key,
        default_headers={"anthropic-beta": "managed-agents-2026-04-01"},
    )

    specialist_ids = {}
    for spec in SPECIALISTS:
        agent = client.beta.agents.create(
            name=spec["name"],
            model=spec["model"],
            system=spec["system"],
            tools=[{"type": "agent_toolset_20260401"}],
            metadata={
                "hackathon": "partner-basecamp-2026",
                "track": "specialist-swarm",
                "org": "SAV-SOC",
                "role": spec["key"],
            },
        )
        specialist_ids[spec["key"]] = agent.id
        print(f"  Created {spec['name']:35s} -> {agent.id}")

    Path(".specialist_ids.json").write_text(json.dumps(specialist_ids, indent=2))
    print(f"\nSaved {len(specialist_ids)} specialist IDs to .specialist_ids.json")
    print("Next: python upload_skills.py")


if __name__ == "__main__":
    main()
