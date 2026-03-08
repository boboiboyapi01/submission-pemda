import pandas as pd
import re

def clean_price(price):
    try:
        if not price or not isinstance(price, str):
            return None
        price = re.sub(r'[^\d.]', '', price)  
        return float(price) * 16000
    except ValueError:
        return None

def clean_rating(rating):
    try:
        if not rating or 'Invalid' in rating:
            return None
        # Handle "Rating: ⭐ 4.5 / 5" atau variasi
        match = re.search(r'⭐\s*([\d.]+)\s*/', rating)  
        return float(match.group(1)) if match else None
    except ValueError:
        return None

def clean_colors(colors):
    try:
        if not colors:
            return None
        match = re.search(r'\d+', colors) 
        return int(match.group(0)) if match else None
    except ValueError:
        return None

def clean_size(size):
    try:
        if not size:
            return None
        match = re.search(r'Size:\s*(\w+)', size) 
        return match.group(1) if match else None
    except:
        return None

def clean_gender(gender):
    try:
        if not gender:
            return None
        match = re.search(r'Gender:\s*(\w+)', gender) 
        return match.group(1) if match else None
    except:
        return None

def transform_data(df):
    try:
        print(f"Input to transform: {len(df)} rows")
        df = df.dropna(subset=['Title', 'Price'])
        print(f"After dropna Title/Price: {len(df)} rows")
        # Filter invalid
        df = df[~df['Title'].str.contains('Unknown|invalid|jpeg', na=False, case=False)]
        df = df[~df['Price'].str.contains('jpeg', na=False, case=False)]
        df = df[~df['Rating'].str.contains('Invalid', na=False, case=False)]  # Tambah untuk drop Invalid Rating awal
        print(f"After invalid filter: {len(df)} rows")
        
        # Apply cleaning
        df['Price'] = df['Price'].apply(clean_price)
        df['Rating'] = df['Rating'].apply(clean_rating)
        df['Colors'] = df['Colors'].apply(clean_colors)
        df['Size'] = df['Size'].apply(clean_size)
        df['Gender'] = df['Gender'].apply(clean_gender)
        
        print(f"Null counts after cleaning: \n{df.isnull().sum()}")
        
        df = df.dropna()  
        print(f"After final dropna: {len(df)} rows")
        df = df.drop_duplicates()
        print(f"After drop duplicates: {len(df)} rows")
        
        if not df.empty:
            df['Price'] = df['Price'].astype(float)
            df['Rating'] = df['Rating'].astype(float)
            df['Colors'] = df['Colors'].astype(int)
            df['Size'] = df['Size'].astype(str)
            df['Gender'] = df['Gender'].astype(str)
            df['timestamp'] = pd.to_datetime(df['timestamp'])
        
        return df
    except Exception as e:
        raise RuntimeError(f"Error in transformation: {str(e)}")