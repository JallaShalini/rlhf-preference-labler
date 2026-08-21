from app.utils.agreement import calculate_agreement_rate

def test_calculate_agreement_rate():
    assert calculate_agreement_rate([["A", "A", "A"]]) == 1.0
    assert calculate_agreement_rate([["A", "A", "B"]]) == 0.0
    assert calculate_agreement_rate([["A"], ["B"]]) == 0.0 # Only > 1 labels are counted
    assert calculate_agreement_rate([["A", "A"], ["B", "tie"]]) == 0.5
