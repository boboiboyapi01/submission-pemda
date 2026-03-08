import pandas as pd
from utils.transform import (
    clean_price,
    clean_rating,
    clean_colors,
    clean_size,
    clean_gender,
    transform_data
)

def test_clean_price():
    assert clean_price("$10") == 160000
    assert clean_price("USD 5.5") == 88000
    assert clean_price(None) is None


def test_clean_rating():
    assert clean_rating("Rating: ⭐ 4.5 / 5") == 4.5
    assert clean_rating("Invalid Rating") is None
    assert clean_rating(None) is None


def test_clean_colors():
    assert clean_colors("Colors: 3") == 3
    assert clean_colors("No Colors") is None
    assert clean_colors(None) is None


def test_clean_size():
    assert clean_size("Size: XL") == "XL"
    assert clean_size("Unknown") is None
    assert clean_size(None) is None


def test_clean_gender():
    assert clean_gender("Gender: Men") == "Men"
    assert clean_gender("Unknown") is None
    assert clean_gender(None) is None


def test_transform_data_success():
    raw_data = {
        "Title": ["Test Product"],
        "Price": ["$10"],
        "Rating": ["Rating: ⭐ 4.5 / 5"],
        "Colors": ["Colors: 3"],
        "Size": ["Size: M"],
        "Gender": ["Gender: Unisex"],
        "timestamp": ["2024-01-01 10:00:00"]
    }

    df_raw = pd.DataFrame(raw_data)
    df_clean = transform_data(df_raw)

    assert not df_clean.empty
    assert df_clean.iloc[0]["Price"] == 160000
    assert df_clean.iloc[0]["Rating"] == 4.5
    assert df_clean.iloc[0]["Colors"] == 3
    assert df_clean.iloc[0]["Size"] == "M"
    assert df_clean.iloc[0]["Gender"] == "Unisex"


def test_transform_data_drop_invalid():
    raw_data = {
        "Title": ["invalid product"],
        "Price": ["$10"],
        "Rating": ["Invalid Rating"],
        "Colors": ["Colors: 3"],
        "Size": ["Size: M"],
        "Gender": ["Gender: Men"],
        "timestamp": ["2024-01-01"]
    }

    df_raw = pd.DataFrame(raw_data)
    df_clean = transform_data(df_raw)

    assert df_clean.empty
