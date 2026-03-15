"""
Module 2 — Drill 2: Learner Test File

Write your two pytest test functions below.
The autograder will run these as part of the CI check.
"""

import pandas as pd
import numpy as np
from drill_functions import clean_column, compute_revenue


def test_clean_column():
    col = pd.Series([10,20,np.nan])
    result = clean_column(col)
    assert not result.isna().any()
    assert result.iloc[2] == 15


def test_compute_revenue():
    quantity = pd.Series([1,2,3])
    price = pd.Series([10,20,30])
    revenue = compute_revenue(quantity,price)
    assert revenue.equals(pd.Series([10,40,90]))
