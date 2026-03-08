import pandas as pd
import gspread
from oauth2client.service_account import ServiceAccountCredentials
import psycopg2

def load_to_csv(df, file_path='products.csv'):
    try:
        df.to_csv(file_path, index=False)
    except IOError as e:
        raise ValueError(f"Error saving to CSV: {str(e)}")

def load_to_google_sheets(df, sheet_name='FashionData', credentials_file='google-sheets-api.json'):
    try:
        if 'timestamp' in df.columns:
            df['timestamp'] = df['timestamp'].apply(lambda x: x.isoformat() if pd.notnull(x) else None)
        
        scope = ['https://spreadsheets.google.com/feeds', 'https://www.googleapis.com/auth/drive']
        creds = ServiceAccountCredentials.from_json_keyfile_name(credentials_file, scope)
        client = gspread.authorize(creds)
        sheet = client.open(sheet_name).sheet1
        sheet.clear()
        sheet.insert_rows([df.columns.tolist()] + df.values.tolist())
    except Exception as e:
        raise RuntimeError(f"Error saving to Google Sheets: {str(e)}")

def load_to_postgresql(df, db_name='fashion_db', user='postgres', password='yourpassword', host='localhost', port=5432):
    try:
        conn = psycopg2.connect(dbname=db_name, user=user, password=password, host=host, port=port)
        cur = conn.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS products (
                Title TEXT,
                Price INTEGER,
                Rating REAL,
                Colors INTEGER,
                Size TEXT,
                Gender TEXT,
                timestamp TIMESTAMP
            )
        """)
        for _, row in df.iterrows():
            cur.execute("""
                INSERT INTO products (Title, Price, Rating, Colors, Size, Gender, timestamp)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """, tuple(row))
        conn.commit()
        cur.close()
        conn.close()
    except psycopg2.Error as e:
        raise ValueError(f"Error saving to PostgreSQL: {str(e)}")

def load_data(df):
    load_to_csv(df)
    load_to_google_sheets(df) 
    load_to_postgresql(df)  