---
type: tool
name: "DevOps Security Agent Skills"
category: "Skills & Agent Frameworks"
category_id: "skills-prompts"
tool_type: "skill"
url: "https://github.com/BagelHole/DevOps-Security-Agent-Skills"
repo: "BagelHole/DevOps-Security-Agent-Skills"
status: "reviewed"
description: "Library of 160+ agent skills covering DevOps, security, cloud infrastructure, AI engineering, and compliance, with configs, scripts, and playbooks."
tags:
  - "tool"
  - "category/skills-prompts"
  - "agent-skills"
  - "devops"
  - "security"
  - "kubernetes"
  - "terraform"
  - "compliance"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# DevOps Security Agent Skills

> [!summary] DevOps Security Agent Skills is a library of agent skills that gives coding agents ready-made knowledge, configs, and scripts for DevOps, security, cloud infrastructure, AI platform operations, and compliance work.

## What it does

- Each skill is a `SKILL.md` (the README says 250-400+ lines) with when-to-use guidance, prerequisites, copy-pasteable YAML/JSON/HCL/Bash configs, CLI commands, troubleshooting, and related skills, plus optional `scripts/`, `references/`, and `assets/` folders.
- DevOps skills cover CI/CD (GitHub Actions, GitLab CI, Jenkins), containers, Kubernetes, Helm, ArgoCD, observability (Prometheus, OpenTelemetry, eBPF), and release strategies.
- Security skills cover scanning (Trivy, Semgrep, ZAP), secrets (Vault, SOPS, cloud secret managers), hardening, network security, incident response, and AI security such as MCP server security and prompt-injection defense.
- Infrastructure skills cover AWS, Azure, GCP, Cloudflare, databases, networking, and local AI stacks (Ollama, vLLM, RAG infrastructure, fine-tuning).
- Compliance skills cover SOC2, HIPAA, GDPR, PCI-DSS, ISO 27001, FedRAMP, policy-as-code, audit logging, and disaster recovery.
- Skills follow the open Agent Skills format, so agents load only the frontmatter at startup and read the full skill when a request matches.

## Best for

- Giving Claude Code or Cursor reliable reference material for Kubernetes, Terraform, and cloud tasks.
- Security hardening and compliance prep (SOC2, ISO 27001) for small teams.
- Setting up local AI infrastructure such as Ollama or vLLM servers.
- Browsing as a human reference library of configs and runbooks, even without an agent.

## Quick start

Install all skills, or only the ones you need, with the skills.sh CLI:

```bash
npx skills add bagelhole/DevOps-Security-Agent-Skills
npx skills add bagelhole/DevOps-Security-Agent-Skills --list
npx skills add bagelhole/DevOps-Security-Agent-Skills --skill kubernetes-ops --skill hashicorp-vault -a cursor -y
```

You can also clone it (`git clone https://github.com/bagelhole/DevOps-Security-Agent-Skills.git ~/.skills/devops-security`) or add it as a git submodule.

## Things to know

- MIT licensed.
- Skill counts differ inside the repo: the GitHub description says 80+ skills while the README badge says 160+.
- Installing everything adds a very large skill set; installing only the domains you use keeps agent skill lists manageable.
- Works with any agent that reads Agent Skills, including Claude Code, Cursor, Codex, OpenCode, and Cline.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [BagelHole/DevOps-Security-Agent-Skills](https://github.com/BagelHole/DevOps-Security-Agent-Skills) · Shell · MIT
- Stars: 1,300 · Forks: 186 · Open issues: 6
- Topics: agent-skills, agentic-ai, ai-agents, aws, cheatsheets, compliance, devops, docker, infrastructure-as-code, kubernetes, security, sre, terraform
- Last push: 2026-05-22
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/BagelHole/DevOps-Security-Agent-Skills
- Agent Skills format: https://agentskills.io

## Related

- Category: [[Skills & Agent Frameworks]]
- See also: [[Matt Pocock Skills]] (another installable skill pack, focused on engineering workflow)
