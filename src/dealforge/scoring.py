from .models import Opportunity


def score_opportunity(opportunity: Opportunity) -> float:
    """Deterministic 0-100 score; AI supplies evidence, not arithmetic."""
    savings_score = min(opportunity.estimated_savings / 100_000, 1.0) * 35
    roi_score = min(opportunity.roi_multiple / 10, 1.0) * 30
    evidence_score = min(len(opportunity.evidence) / 5, 1.0) * 20
    confidence_score = max(0.0, min(opportunity.confidence, 1.0)) * 15
    return round(savings_score + roi_score + evidence_score + confidence_score, 2)


def rank_opportunities(opportunities: list[Opportunity]) -> list[Opportunity]:
    return sorted(opportunities, key=score_opportunity, reverse=True)
