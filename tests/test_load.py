import pandas as pd
from unittest.mock import patch, MagicMock
from utils.load import load_to_csv, load_to_google_sheets, load_to_postgresql

def sample_df():
    return pd.DataFrame({
        "Title": ["Test Product"],
        "Price": [160000],
        "Rating": [4.5],
        "Colors": [3],
        "Size": ["M"],
        "Gender": ["Men"],
        "timestamp": [pd.Timestamp("2024-01-01 10:00:00")]
    })


def test_load_to_csv(tmp_path):
    df = sample_df()
    file_path = tmp_path / "test.csv"

    load_to_csv(df, file_path)

    assert file_path.exists()
    loaded_df = pd.read_csv(file_path)
    assert not loaded_df.empty


@patch("utils.load.gspread.authorize")
@patch("utils.load.ServiceAccountCredentials.from_json_keyfile_name")
def test_load_to_google_sheets(mock_creds, mock_authorize):
    df = sample_df()

    mock_sheet = MagicMock()
    mock_client = MagicMock()
    mock_client.open.return_value.sheet1 = mock_sheet
    mock_authorize.return_value = mock_client

    load_to_google_sheets(df, sheet_name="TestSheet", credentials_file="fake.json")

    mock_sheet.clear.assert_called_once()
    mock_sheet.insert_rows.assert_called_once()


@patch("utils.load.psycopg2.connect")
def test_load_to_postgresql(mock_connect):
    df = sample_df()

    mock_conn = MagicMock()
    mock_cursor = MagicMock()
    mock_conn.cursor.return_value = mock_cursor
    mock_connect.return_value = mock_conn

    load_to_postgresql(
        df,
        db_name="testdb",
        user="test",
        password="test",
        host="localhost",
        port=5432
    )

    assert mock_cursor.execute.called
    mock_conn.commit.assert_called_once()
    mock_conn.close.assert_called_once()
