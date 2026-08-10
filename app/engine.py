from __future__ import annotations
from dataclasses import asdict
from .domain import Opportunity

class OpportunityEngine:
    def rank(self, opportunities: list[Opportunity]) -> list[Opportunity]:
        return sorted(opportunities, key=lambda x: x.score, reverse=True)

    def roi(self, opportunity: Opportunity) -> dict:
        return {
            'annual_cost': opportunity.annual_cost,
            'annual_savings': opportunity.annual_savings,
            'deal_value': opportunity.deal_value,
            'roi_multiple': round(opportunity.roi_multiple, 2),
            'payback_months': round(opportunity.deal_value / opportunity.annual_savings * 12, 1) if opportunity.annual_savings else None,
        }

    def serialize(self, opportunity: Opportunity) -> dict:
        data = asdict(opportunity)
        data['score'] = opportunity.score
        data['roi_multiple'] = opportunity.roi_multiple
        return data
