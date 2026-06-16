---
name: intel-enrichment
description: SAV SOC threat intelligence enrichment for IOCs including IPs, domains, hashes, and JA3 signatures.
---

# SAV SOC — Intel Enrichment Skill

## Purpose
Enrich IOCs (IPs, domains, hashes, JA3) with threat intelligence context.

## Simulated Threat Intelligence Database

### Known Malicious IPs
| IP | Reputation | Associated Malware | Confidence |
|---|---|---|---|
| 185.220.101.47 | MALICIOUS | LockBit 3.0 C2 | HIGH |
| 185.220.101.45 | MALICIOUS | Brute force / scanning | HIGH |
| 194.165.16.72 | SUSPICIOUS | Unknown RAT C2 | MEDIUM |
| 10.0.0.0/8 | INTERNAL | — | N/A |

### Known Malicious Domains
| Domain | Category | Malware Family |
|---|---|---|
| savcorp-external.com | Lookalike/Phishing | LockBit affiliate |
| update-service32.com | C2 | Cobalt Strike |
| cdn-delivery-net.org | C2 | Generic RAT |

### Known Malicious Hashes (MD5)
| Hash | Malware | First Seen |
|---|---|---|
| d41d8cd98f00b204e9800998ecf8427e | LockBit 3.0 dropper | 2026-05-12 |
| 5d41402abc4b2a76b9719d911017c592 | Cobalt Strike beacon | 2026-04-03 |

### JA3 Signatures
| JA3 Hash | Tool | Risk |
|---|---|---|
| 51c64c77e60f3980eea90869b68c58a8 | Cobalt Strike | CRITICAL |
| 6734f37431670b3ab4292b8f60f29984 | Metasploit | CRITICAL |

## Enrichment Output Format
For each IOC return:
- IOC value
- IOC type (IP/domain/hash/JA3)
- Reputation (MALICIOUS/SUSPICIOUS/CLEAN/UNKNOWN)
- Associated malware family
- Confidence level
- First seen / last seen
- Recommended action (BLOCK/MONITOR/INVESTIGATE)
