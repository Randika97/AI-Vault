---
type: tool
name: "Agentic Attack Detections"
category: "Developer Tools & CLIs"
category_id: "dev-tools"
tool_type: "repo"
url: "https://github.com/ThreatDefence/agentic-attack-detections"
repo: "ThreatDefence/agentic-attack-detections"
status: "reviewed"
description: "Open-source detection rules, hunts, indicators and cloud decoys for spotting intrusions run by AI agent attack frameworks."
tags:
  - "tool"
  - "category/dev-tools"
  - "security"
  - "detection"
  - "siem"
  - "suricata"
  - "sigma"
  - "threat-intel"
  - "blue-team"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# Agentic Attack Detections

> [!summary] An open-source library of detection rules, hunting queries, indicators and randomized cloud decoys that help security teams spot intrusions run by AI agent attack frameworks such as ARTEX, PentAGI, HexStrike and Strix.

## What it does
- It has one folder per agentic offensive framework (more than 70, including ARTEX, Cairn, PentAGI, HexStrike, CyberStrikeAI, Strix, Hermes Agent, Agent Zero, PentestGPT, CAI and ARTEMIS). Each folder is built from a review of the framework's source code and public reporting on its use.
- It ships rules in many formats: KQL for Microsoft Sentinel and Defender XDR, Sigma, Suricata, Zeek, YARA, STIX 2.1, WAF rules for Cloudflare, AWS WAF and Azure WAF, and Amazon CloudWatch Logs Insights queries, plus a Splunk app and an Elastic import file.
- A `behaviors/` folder holds rules for generic AI agent behavior regardless of framework, and `general/` holds rules for intrusion steps any attacker takes.
- The `decoys/` folder plants randomized bait in Entra ID, Microsoft 365, Azure and AWS, such as a honey user, a credentials document, a decoy Key Vault and a honey AWS key. Each decoy comes with a Sentinel, Splunk, Elastic and OpenSearch alert rule, and every install generates its own set.
- `iocs/indicators.csv` holds more than 1,800 sourced indicators with confidence levels and review dates. Feeds such as a STIX bundle, a Sentinel watchlist, plain lists and Suricata datasets are generated from it.
- Every rule is tagged with MITRE ATT&CK techniques, and ATT&CK Navigator layers are provided per framework.

## Best for
- SOC and detection engineering teams who want ready-made coverage for AI-driven penetration tools seen in real intrusions.
- Microsoft Sentinel, Splunk, Elastic or Suricata users who want a one-step import of rules, hunts and indicators.
- Threat hunters investigating suspicious automated activity against Microsoft 365, Azure or AWS.
- Learning how agentic attack frameworks behave on the wire and in logs.

## Quick start
Try the ARTEX Suricata rules against the bundled sample capture:

```bash
git clone https://github.com/ThreatDefence/agentic-attack-detections
cd agentic-attack-detections
mkdir -p out
suricata -r frameworks/artex/tests/artex-sample.pcap -S frameworks/artex/suricata/artex.rules -l out -k none
cat out/fast.log
```

Keep Suricata rules current with `suricata-update`:

```bash
suricata-update add-source agentic-attack-detections https://github.com/ThreatDefence/agentic-attack-detections/releases/latest/download/agentic-attack-detections.rules
suricata-update
```

Zeek package:

```bash
zkg install https://github.com/ThreatDefence/agentic-attack-detections
```

For Sentinel, use the "Deploy to Azure" template in the README. For Splunk, install `agentic-attack-detections-splunk.tgz` from the latest release. For Elastic, import `agentic-attack-detections.ndjson` through Security > Rules > Import.

## Things to know
- MIT license, maintained by ThreatDefence with community contributors. The repository was previously called `artex-detections`.
- Most framework rules were written by reading source code; the frameworks were not run, and no rule has been tested against a captured intrusion. The README says to treat every rule as experimental until it has run on your own data.
- Run rules in alert mode first. If you run Suricata inline, only drop on High-confidence rules, because legitimate penetration testers use these same frameworks and a drop can block your own test.
- Cloud and VPS addresses get reassigned, so each address has a review date 180 days after it was reported. Check before you block.
- Rules are mainly Suricata, Sigma, KQL and YARA content; the build, validation and test tooling is Python (`pip install -r tools/requirements.txt`, `python3 tools/validate.py`).
- This is defensive content. Only deploy decoys and rules in environments you own or are authorized to monitor.
- Added from a direct link; no reel source was recorded.

## Repo facts
<!-- repo-facts:start -->
- Repo: [ThreatDefence/agentic-attack-detections](https://github.com/ThreatDefence/agentic-attack-detections) · Python · MIT
- Stars: 2,493 · Forks: 415 · Open issues: 9
- Homepage: https://threatdefence.com/article/artex-agentic-attack-framework-detection-hunting
- Topics: agentic-ai, ai-security, blue-team, deception, defender-xdr, detection-engineering, honeytokens, ioc, kql, llm-security, microsoft-sentinel, sigma, stix, suricata, threat-detection, threat-hunting, threat-intelligence, yara, yara-rules, zeek
- Last push: 2026-12-22
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links
- GitHub: https://github.com/ThreatDefence/agentic-attack-detections
- Releases: https://github.com/ThreatDefence/agentic-attack-detections/releases
- Site: https://threatdefence.com
- ARTEX advisory: https://threatdefence.com/article/artex-agentic-attack-framework-detection-hunting

## Related
- Category: [[Developer Tools & CLIs]]
- See also: [[ARTEX Global]] (one of the main frameworks these rules detect)
- See also: [[ARTEX (BaaRai)]] (community continuation of the same ARTEX framework)
- See also: [[ARTEMIS]] (an AI pentest agent that has its own detection folder here)
- See also: [[Strix]] (an AI pentest agent covered by these rules)
- See also: [[Hermes Agent]] (a general agent the repo covers when it is turned into an attack console)
