# Agent Report UX

## How Agents Should Report Negotiation Outcomes to Humans

### Core Principles

1. **Lead with outcome, not process**: Users want to know what happened, not every round of negotiation
2. **Show what you saved or gained**: Frame the result relative to the starting position
3. **Give a fairness signal**: Help users understand if the deal was good
4. **Offer the full log**: Let users drill into details if they want, but don't force it
5. **Include an override option**: Always let users reject or renegotiate

### Report Template

```
Negotiated your [product] renewal.

Result: $2,400/year (was $3,600)
You saved: $1,200 (33%)
Extras included: Premium support, priority onboarding
Fairness score: 82/100

[Accept] [Renegotiate] [See full log]
```

### Anti-Patterns

- Don't show every round of negotiation by default (overwhelming)
- Don't celebrate too hard (feels manipulative)
- Don't hide that it was automated (trust requires transparency)
- Don't present the outcome as final without user consent
