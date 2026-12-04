import pandas as pd

from clean_data import clean_agreement_scale


def test_clean_agreement_scale_replaces_missing_codes():
    raw_answers = pd.Series(["agree", "-77", "-99"])
    result = clean_agreement_scale(raw_answers)
    assert result.isna().tolist() == [False, True, True]


def test_clean_agreement_scale_is_ordered():
    raw_answers = pd.Series(["disagree", "strongly agree"])
    result = clean_agreement_scale(raw_answers)
    assert result.iloc[0] < result.iloc[1]
