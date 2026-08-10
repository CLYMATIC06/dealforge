# DealForge Architecture

```text
ChatGPT
  |
  v
DealForge App / MCP
  |
  v
Orchestrator
  |---- Research Agent
  |---- Pain Detection Agent
  |---- Evidence Agent
  |---- ROI Engine
  |---- Solution Agent
  |---- Proposal Agent
  |
  v
Opportunity Store
  |
  v
Outcome / Learning Loop
```

## Design rules

### Deterministic core

Financial calculations, scoring formulas, validation rules and state transitions should be deterministic and testable.

### AI layer

LLMs perform research synthesis, classification, hypothesis generation, solution design and natural-language interaction. AI outputs must cite or reference evidence where factual claims are made.

### Connector layer

External systems are accessed through explicit tools/connectors. Each tool declares whether it is read-only or mutating.

### Approval boundary

Tools that send messages, sign agreements, spend funds, modify production systems or otherwise create consequential external effects are approval-gated until a verified authorization model exists.

### Learning loop

```text
Opportunity -> Action -> Outcome -> Measurement -> Feedback -> Better ranking
```

The system should preserve the original evidence, decision, action and outcome so successful patterns can become reusable playbooks.
