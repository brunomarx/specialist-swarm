# SAV SOC — Security Alert: RANSOMWARE-C2-2026-001

## Alert Metadata
- **Alert ID:** RANSOMWARE-C2-2026-001
- **Timestamp:** 2026-06-16 14:32:11 UTC
- **Detection Source:** SAV NDR (Network Detection & Response)
- **Severity (Initial):** HIGH
- **Status:** OPEN

## Host Information
- **Affected Host:** WKSTN-FIN-042
- **IP Address:** 192.168.10.42
- **Hostname:** fin-workstation-042.sav-internal.local
- **OS:** Windows 11 Pro (22H2)
- **Department:** Finance
- **User:** j.martinez@savcorp.com
- **Last Login:** 2026-06-16 08:14:22 UTC

## Network Indicators
- **Destination IP:** 185.220.101.47
- **Destination Port:** 443
- **Protocol:** HTTPS (suspicious — cert invalid, self-signed)
- **Bytes Out:** 2.4 MB in 4 minutes
- **Beacon Interval:** Every 60 seconds (highly regular)
- **JA3 Hash:** 51c64c77e60f3980eea90869b68c58a8 (known Cobalt Strike fingerprint)

## File System Indicators
- **Suspicious Process:** C:\Users\j.martinez\AppData\Roaming\svchost32.exe
- **Parent Process:** winword.exe (Microsoft Word)
- **File Hash (MD5):** d41d8cd98f00b204e9800998ecf8427e
- **File Created:** 2026-06-16 14:28:03 UTC (4 minutes before beacon)
- **Persistence:** HKCU\Software\Microsoft\Windows\CurrentVersion\Run key added

## Email Context
- **Trigger Email:** "Q2 Budget Review — Action Required.docx"
- **Sender:** finance-updates@savcorp-external.com (lookalike domain)
- **Received:** 2026-06-16 14:25:11 UTC
- **Attachment:** Budget_Review_Q2_2026.docx (macro-enabled)

## Additional Context
- **EDR Status:** Defender ATP alert suppressed (tampered)
- **Similar Alerts:** 0 other hosts currently affected
- **Threat Intel Match:** Destination IP matches LockBit 3.0 C2 infrastructure (confidence: HIGH)
- **Data at Risk:** Finance department shared drives (~450GB), CFO mailbox access confirmed
