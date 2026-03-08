from utils.extract import extract_data
from utils.transform import transform_data
from utils.load import load_data

def main():
    raw_data = extract_data()
    print(f"Raw data shape: {raw_data.shape}")  
    cleaned_data = transform_data(raw_data)
    print(f"Cleaned data shape: {cleaned_data.shape}") 
    load_data(cleaned_data)
    print("ETL completed successfully.")

if __name__ == "__main__":
    main()