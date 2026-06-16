---
name: response-playbook
description: SAV SOC incident response playbook for containment, eradication, and recovery steps.
---

# SAV SOC — Response Playbook Skill

## Purpose
Provide containment, eradication, and recovery steps for security incidents.

## Ransomware / C2 Response Playbook

### Immediate Containment (0-15 minutes)
1. **Isolate host** — remove from network via EDR or switch port disable
2. **Reset user credentials** — disable AD account, reset password, revoke sessions
3. **Block C2 IP/domain** — firewall rule, DNS sinkhole
4. **Preserve evidence** — memory dump, disk image before any remediation
5. **Notify stakeholders** — SOC lead, CISO, affected department head

### Short-term Eradication (15-60 minutes)
1. **Hunt for lateral movement** — check all hosts that communicated with affected host in last 24h
2. **Search for persistence mechanisms** — registry run keys, scheduled tasks, startup folders
3. **Block lookalike domain** — email gateway rule for sender domain
4. **Scan email gateway** — find all recipients of the phishing email
5. **Check shared drive access logs** — identify any files accessed/modified

### Recovery (1-4 hours)
1. **Reimage affected host** — do not attempt cleanup, reimage from golden image
2. **Restore from backup** — verify backup integrity before restore
3. **Re-enable user account** — only after host is clean and credentials reset
4. **Monitor for re-infection** — enhanced logging for 72 hours post-incident

### Post-Incident (24-72 hours)
1. **Root cause analysis** — how did the phishing email bypass filters?
2. **Lessons learned** — update playbooks, email filtering rules
3. **User awareness** — notify finance department of phishing campaign
4. **Threat intel share** — submit IOCs to threat intel feeds

## Escalation Triggers
- More than 1 host affected → P1 Major Incident
- Confirmed data exfiltration → notify DPO (GDPR)
- Executive user affected → notify CISO immediately
- Ransom note found → engage incident response retainer

## Output Format
Return:
- Immediate actions (prioritised, numbered)
- Short-term actions
- Escalation recommendations
- Estimated time to containment
- Resources required
