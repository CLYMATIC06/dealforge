from dealforge.models import Evidence, Opportunity
from dealforge.scoring import rank_opportunities, score_opportunity


def test_score_is_bounded():
    opportunity = Opportunity(
        company="Acme",
        industry="logistics",
        problem="manual reconciliation",
        evidence=[Evidence("test", "https://example.com", "manual work")],
        estimated_annual_cost=1_000_000,
        estimated_savings=400_000,
        estimated_deal_value=100_000,
        confidence=0.9,
    )
    assert 0 <= score_opportunity(opportunity) <= 100


def test_ranking_prefers_high_value_opportunity():
    low = Opportunity("A", "retail", "x", estimated_savings=10_000, estimated_deal_value=5_000)
    high = Opportunity("B", "retail", "x", estimated_savings=500_000, estimated_deal_value=50_000)
    assert rank_opportunities([low, high])[0].company == "B"
