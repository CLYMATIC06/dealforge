from __future__ import annotations
from dataclasses import dataclass
from .domain import Evidence, Opportunity

@dataclass
class ResearchTarget:
    company: str
    industry: str
    signals: list[str]
    source_urls: list[str]

class ResearchEngine:
    """Turns externally collected company signals into auditable opportunities.

    Network collection is intentionally injected so the core remains testable and
    can later be backed by web search, MCP tools, or customer data connectors.
    """
    def discover(self, targets: list[ResearchTarget], average_annual_cost: float = 240000,
                 savings_rate: float = .45, deal_rate: float = .20) -> list[Opportunity]:
        results = []
        for target in targets:
            if not target.signals:
                continue
            savings = average_annual_cost * savings_rate
            deal = max(100000, savings * deal_rate)
            evidence = [Evidence(source='research', claim=s, confidence=.8, url=(target.source_urls[i] if i < len(target.source_urls) else None)) for i, s in enumerate(target.signals)]
            results.append(Opportunity(target.company, target.signals[0], f'AI automation for {target.industry} operations', average_annual_cost, savings, deal, .8, evidence, metadata={'industry': target.industry}))
        return results
