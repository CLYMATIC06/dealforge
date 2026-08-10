from dataclasses import dataclass, field
from datetime import datetime
from typing import Literal


@dataclass(slots=True)
class Evidence:
    source: str
    url: str
    claim: str
    confidence: float = 0.0


@dataclass(slots=True)
class Opportunity:
    company: str
    industry: str
    problem: str
    evidence: list[Evidence] = field(default_factory=list)
    estimated_annual_cost: float = 0.0
    estimated_savings: float = 0.0
    estimated_deal_value: float = 0.0
    confidence: float = 0.0
    status: Literal["new", "validated", "pursue", "rejected"] = "new"
    discovered_at: datetime = field(default_factory=datetime.utcnow)

    @property
    def roi_multiple(self) -> float:
        if self.estimated_deal_value <= 0:
            return 0.0
        return self.estimated_savings / self.estimated_deal_value
