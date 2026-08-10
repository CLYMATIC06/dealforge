from dataclasses import dataclass

from .models import Evidence, Opportunity


@dataclass(slots=True)
class ResearchResult:
    opportunities: list[Opportunity]
    query: str


def build_opportunity(
    company: str,
    industry: str,
    problem: str,
    source_url: str,
    source_claim: str,
    annual_cost: float,
    savings_rate: float = 0.35,
    deal_rate: float = 0.25,
    confidence: float = 0.7,
) -> Opportunity:
    savings = max(0.0, annual_cost * savings_rate)
    deal_value = max(0.0, savings * deal_rate)
    evidence = [Evidence(source="web-research", url=source_url, claim=source_claim, confidence=confidence)]
    return Opportunity(
        company=company,
        industry=industry,
        problem=problem,
        evidence=evidence,
        estimated_annual_cost=annual_cost,
        estimated_savings=savings,
        estimated_deal_value=deal_value,
        confidence=confidence,
    )
