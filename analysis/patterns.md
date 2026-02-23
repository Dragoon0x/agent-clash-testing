# Negotiation Patterns

## Identified Patterns from Agent Clash Testing

### 1. The Anchor Race
Whichever agent states a concrete number first tends to set the negotiation range. Both agents attempt to get the other to anchor.

**Design implication**: Agents need explicit first-mover strategy configuration.

### 2. The Empathy Trap
Brand agents trained to be "helpful" and "customer-first" concede faster than necessary. User agents can exploit this by expressing frustration early.

**Design implication**: Helpfulness needs a backbone parameter. Being helpful doesn't mean giving everything away.

### 3. The Deadlock Spiral
Two agents with firm parameters and no flexibility logic will loop until max rounds. Neither has a reason to concede.

**Design implication**: Mandatory escalation triggers and human handoff protocols are not optional.

### 4. The Trust Gap
Even when outcomes are fair, users report discomfort with fully automated negotiations. They want to feel included without having to do the work.

**Design implication**: Transparency logs and "witnessed consent" moments are essential.

### 5. The Bundling Escape
When price negotiation stalls, the first agent to introduce bundling (adding value instead of reducing price) tends to break the deadlock.

**Design implication**: Agents should have bundling strategies as fallback tactics.

### 6. The Loyalty Lever
Long-term customer history significantly shifts negotiation dynamics. Brand agents that recognize loyalty and adjust accordingly produce better satisfaction scores.

**Design implication**: Agents need access to relationship history, not just current transaction context.
