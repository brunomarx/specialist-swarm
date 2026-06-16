---
name: mitre-lookup
description: SAV SOC MITRE ATT&CK technique mapping and kill chain analysis for observed attack indicators.
---

# SAV SOC — MITRE ATT&CK Lookup Skill

## Purpose
Map observed indicators to MITRE ATT&CK techniques and tactics.

## Common Technique Mappings

### Initial Access
- T1566.001 — Spearphishing Attachment (malicious Word doc)
- T1566.002 — Spearphishing Link
- T1190 — Exploit Public-Facing Application

### Execution
- T1059 — Command and Scripting Interpreter
- T1204.002 — User Execution: Malicious File (user opened Word doc)
- T1047 — Windows Management Instrumentation

### Persistence
- T1547.001 — Boot or Logon Autostart: Registry Run Keys
- T1053 — Scheduled Task/Job

### Defense Evasion
- T1562.001 — Impair Defenses: Disable or Modify Tools (Defender ATP tampered)
- T1036 — Masquerading (svchost32.exe)
- T1027 — Obfuscated Files or Information

### Command and Control
- T1071.001 — Application Layer Protocol: Web Protocols (HTTPS C2)
- T1573 — Encrypted Channel
- T1008 — Fallback Channels
- T1568 — Dynamic Resolution

### Exfiltration
- T1041 — Exfiltration Over C2 Channel
- T1048 — Exfiltration Over Alternative Protocol

### Impact
- T1486 — Data Encrypted for Impact (ransomware)
- T1490 — Inhibit System Recovery

## JA3 Known Signatures
- 51c64c77e60f3980eea90869b68c58a8 — Cobalt Strike default profile
- 6734f37431670b3ab4292b8f60f29984 — Metasploit
- 769a0e8f8c576b4a47a8e9b7b6a9a9a9 — Generic RAT

## Output Format
Return:
- List of matched MITRE techniques with IDs and names
- Tactics covered (Initial Access, Execution, Persistence, etc.)
- Kill chain stage assessment
- Confidence level per technique
