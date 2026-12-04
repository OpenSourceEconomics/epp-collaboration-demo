"""Clean the raw data of the course survey."""

import pandas as pd


def clean_data(raw):
    """Clean the raw survey data.

    Args:
        raw (pd.DataFrame): The raw survey data.

    Returns:
        pd.DataFrame: The cleaned survey data.

    """
    df = pd.DataFrame(index=raw.index)
    df["coding_genius"] = clean_agreement_scale(raw["Q001"])
    df["learned_a_lot"] = clean_agreement_scale(raw["Q002"])
    df["favorite_language"] = clean_favorite_language(raw["Q003"])
    return df


def clean_agreement_scale(raw_answers):
    """Convert answers on a five-point agreement scale to an ordered categorical.

    Args:
        raw_answers (pd.Series): The raw answers, with -77 and -99 for missing values.

    Returns:
        pd.Series: The cleaned answers.

    """
    answers = raw_answers.replace({"-77": pd.NA, "-99": pd.NA})
    categories = ["strongly disagree", "disagree", "neutral", "agree", "strongly agree"]
    dtype = pd.CategoricalDtype(categories=categories, ordered=True)
    return answers.astype(dtype)


def clean_favorite_language(raw_answers):
    """Clean the answers on the favourite programming language.

    Args:
        raw_answers (pd.Series): The raw answers, with -77 and -99 for missing values.

    Returns:
        pd.Series: The cleaned answers.

    """
    answers = raw_answers.replace({"-77": pd.NA, "-99": pd.NA})
    answers = answers.str.lower().str.strip()
    return answers.astype(pd.CategoricalDtype())
