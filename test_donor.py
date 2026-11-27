from donor import check_eligibility

def test_eligible():
    assert check_eligibility(25, 60) == "Eligible"

def test_age_below_18():
    assert check_eligibility(17, 60) == "Not Eligible"

def test_age_above_65():
    assert check_eligibility(66, 60) == "Not Eligible"

def test_weight_below_50():
    assert check_eligibility(25, 49) == "Not Eligible"

def test_minimum_conditions():
    assert check_eligibility(18, 50) == "Eligible"