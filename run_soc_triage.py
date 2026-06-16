"""
Run the SAV SOC triage swarm against the ransomware C2 alert.

Streams events in real time so you can watch the parallel specialist
fan-out — this is the demo, narrate it live.

Saves the incident report to outputs/incident-report.md

Usage:
    python run_soc_triage.py
"""

import os
from pathlib import Path
from datetime import datetime

from anthropic import Anthropic

ALERT_PATH = Path("synthetic-data/alert-ransomware-c2.md")
OUTPUT_DIR = Path("outputs")


def main() -> None:
    if not os.environ.get("ANTHROPIC_API_KEY"):
        raise SystemExit("Set ANTHROPIC_API_KEY before running.")

    if not Path(".coordinator_id").exists() or not Path(".environment_id").exists():
        raise SystemExit(
            "Missing .coordinator_id or .environment_id. "
            "Run create_specialists.py, upload_skills.py, create_coordinator.py first."
        )

    coordinator_id = Path(".coordinator_id").read_text().strip()
    environment_id = Path(".environment_id").read_text().strip()

    if not ALERT_PATH.exists():
        raise SystemExit(f"Alert file missing: {ALERT_PATH}")

    client = Anthropic()

    print("=" * 60)
    print("  SAV SECURITY OPERATIONS CENTER")
    print("  Incident Triage — Ransomware C2 Beacon")
    print("=" * 60)
    print(f"\nLoading alert: {ALERT_PATH.name}")
    alert_text = ALERT_PATH.read_text()

    print(f"Starting session against SOC Lead {coordinator_id}...")
    session = client.beta.sessions.create(
        agent=coordinator_id,
        environment_id=environment_id,
        title="SAV SOC — RANSOMWARE-C2-2026-001",
    )
    Path(".last_session_id").write_text(session.id)

    user_message = (
        "A critical security alert has just been escalated. "
        "Please run the standard SOC triage process:\n"
        "1. Read the alert yourself.\n"
        "2. Delegate to all four specialists in parallel.\n"
        "3. Synthesise their replies.\n"
        "4. Produce a complete incident report in Markdown.\n\n"
        "Time is critical. Move fast.\n\n"
        f"{alert_text}"
    )

    print("\n" + "=" * 60)
    print("  LIVE EVENT STREAM")
    print("=" * 60 + "\n")

    final_text_parts: list[str] = []

    with client.beta.sessions.events.stream(session.id) as stream:
        client.beta.sessions.events.send(
            session.id,
            events=[
                {
                    "type": "user.message",
                    "content": [{"type": "text", "text": user_message}],
                }
            ],
        )
        for event in stream:
            t = event.type
            ts = datetime.utcnow().strftime("%H:%M:%S")

            if t == "session.thread_created":
                print(f"  [{ts}] 🚀 SPAWNED    {event.agent_name}", flush=True)
            elif t == "session.thread_status_running":
                name = getattr(event, "agent_name", "?")
                print(f"  [{ts}] ⚡ RUNNING    {name}", flush=True)
            elif t == "agent.thread_message_sent":
                print(f"  [{ts}] → DELEGATED  {event.to_agent_name}", flush=True)
            elif t == "agent.thread_message_received":
                print(f"  [{ts}] ← RECEIVED   {event.from_agent_name}", flush=True)
            elif t == "agent.tool_use":
                print(f"  [{ts}] 🔧 TOOL       {getattr(event, 'name', '?')}", flush=True)
            elif t == "agent.message":
                for block in event.content:
                    if getattr(block, "type", None) == "text":
                        final_text_parts.append(block.text)
                        print(block.text, end="", flush=True)
            elif t == "session.status_idle":
                print("\n\n" + "=" * 60)
                print("  SWARM COMPLETE")
                print("=" * 60)
                break

    # Save incident report
    OUTPUT_DIR.mkdir(exist_ok=True)
    report_path = OUTPUT_DIR / "incident-report.md"
    report_content = "".join(final_text_parts)
    report_path.write_text(report_content)
    print(f"\n✅ Incident report saved to {report_path}")

    # Also save a triage summary
    summary_path = OUTPUT_DIR / "triage-summary.txt"
    summary_path.write_text(
        f"SAV SOC — Incident Triage Summary\n"
        f"Alert: RANSOMWARE-C2-2026-001\n"
        f"Timestamp: {datetime.utcnow().isoformat()}Z\n"
        f"Session: {session.id}\n"
        f"Coordinator: {coordinator_id}\n"
        f"Report: {report_path}\n"
    )

    print(f"\nView full session (all sub-agent threads) at:")
    print(f"  https://platform.claude.com/sessions/{session.id}")
    print(f"\nOpen the incident report:")
    print(f"  cat {report_path}")


if __name__ == "__main__":
    main()
