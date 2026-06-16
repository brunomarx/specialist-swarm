---
name: triage-playbook
description: SAV SOC triage playbook for severity classification, blast radius assessment, and priority assignment.
---

# SAV SOC — Triage Playbook Skill

## Purpose
Classify alert severity, assign priority, identify affected assets, and determine blast radius.

## Severity Matrix

| Score | Severity | Criteria |
|---|---|---|
| 1 | CRITICAL | Ransomware confirmed, data exfiltration active, C2 established, >5 hosts |
| 2 | HIGH | C2 beacon detected, persistence established, finance/exec user affected |
| 3 | MEDIUM | Suspicious process, no confirmed C2, isolated host |
| 4 | LOW | Policy violation, no malicious indicators |

## Triage Checklist

1. **Identify affected assets** — hostname, IP, department, user role
2. **Assess blast radius** — how many hosts reachable from this host?
3. **Check user privilege level** — standard user vs admin vs finance/exec
4. **Confirm C2 indicators** — beacon regularity, JA3 hash, destination reputation
5. **Check EDR/AV status** — tampered? disabled? bypassed?
6. **Assess data at risk** — what shares/mailboxes does this user have access to?
7. **Assign severity** — use matrix above
8. **Recommend immediate containment** — isolate? monitor? escalate?

## Output Format
Return a structured triage assessment:
- Severity: CRITICAL/HIGH/MEDIUM/LOW
- Priority: P1/P2/P3
- Affected assets list
- Blast radius estimate
- Immediate recommended action
- Escalation required: YES/NO
