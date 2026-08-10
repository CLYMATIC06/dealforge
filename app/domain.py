from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any, Literal
Status = Literal['new','validated','proposed','contacted','qualified','won','lost','delivered']
@dataclass
class Evidence:
    source: str
    claim: str
    confidence: float = 0.0
    url: str | None = None
@dataclass
class Opportunity:
    company: str
    problem: str
    solution: str
    annual_cost: float
    annual_savings: float
    deal_value: float
    confidence: float
    evidence: list[Evidence] = field(default_factory=list)
    status: Status = 'new'
    metadata: dict[str, Any] = field(default_factory=dict)
    @property
    def roi_multiple(self) -> float:
        return self.annual_savings / self.deal_value if self.deal_value else 0.0
    @property
    def score(self) -> float:
        roi = min(self.roi_multiple / 5.0, 1.0)
        evidence = min(len(self.evidence) / 5.0, 1.0)
        return round(100 * (0.45*self.confidence + 0.35*roi + 0.20*evidence), 2)
