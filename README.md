# Agent Clash Testing

> **Experimental Project** | This is exploratory, not production-ready. Read [DISCLAIMER.md](DISCLAIMER.md) and [DYOR.md](DYOR.md) before using. No warranties. No professional advice. Use at your own risk.


**What happens when AI agents negotiate with each other on behalf of brands and users?**

We're heading toward a world where your personal AI agent talks to a brand's AI agent on your behalf. You want the best deal. The brand wants to maximize revenue. Nobody is designing for what happens in that space between.

This repo is the research layer for multi-agent negotiation: structured interaction logs, negotiation patterns, failure modes, and design recommendations.

Created by Dragoon

---

## Quick Start

```bash
git clone https://github.com/Dragoon0x/agent-clash-testing.git
cd agent-clash-testing
pip install -r requirements.txt
python framework/clash-runner.py scenarios/pricing-negotiation.yaml
python framework/outcome-scorer.py logs/2025-q1/log-001-pricing.json
```

## What's Inside

- **Framework**: Tools to run agent-vs-agent negotiations
- **Scenarios**: Pre-built negotiation scenarios (pricing, refunds, upgrades)
- **Logs**: Documented interaction logs with full context
- **Analysis**: Identified patterns, failure modes, and power dynamics
- **Design**: UX recommendations for agent-to-human reporting
- **Scoring**: Fairness, efficiency, and satisfaction metrics

## Scoring Dimensions

| Metric | What It Measures | Range |
|--------|-----------------|-------|
| Fairness Index | Balanced outcome for both parties | 0-100 |
| Efficiency Score | Rounds to resolution vs max allowed | 0-100 |
| Satisfaction Proxy | Predicted satisfaction from goal achievement | 0-100 |
| Trust Preservation | Both agents maintained credibility | 0-100 |
| Escalation Quality | Human handoff was timely and informed | 0-100 |

## Key Patterns

- **The Anchor Race**: Whichever agent states a number first tends to lose
- **The Empathy Trap**: Helpful brand agents concede too fast
- **The Deadlock Spiral**: Two firm agents loop forever without escalation triggers
- **The Trust Gap**: Users don't trust outcomes negotiated entirely between agents

## Legal

This project is experimental. See [DISCLAIMER.md](DISCLAIMER.md), [DYOR.md](DYOR.md), and [LEGAL.md](LEGAL.md) for important information.

MIT License. See [LICENSE](LICENSE) for full terms.

---

*Part of the Agentic Brand Infrastructure collection by Dragoon*
