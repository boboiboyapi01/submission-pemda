import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime

def scrape_page(page_num):
    try:
        if page_num == 1:
            url = "https://fashion-studio.dicoding.dev/"
        else:
            url = f"https://fashion-studio.dicoding.dev/page{page_num}"
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        
        products = []
        for item in soup.find_all('div', class_='collection-card'):  # Update wrapper
            details = item.find('div', class_='product-details') if item.find('div', class_='product-details') else item
            
            # Title: Cari h3 atau p dengan judul
            title_tag = item.find('h3') or item.find('p', class_='title')  # Adjust jika perlu
            title = title_tag.text.strip() if title_tag else None
            
            # Price: Cari span atau p dengan $
            price_tag = item.find('span', class_='price') or item.find('p', string=lambda s: s and '$' in s)
            price = price_tag.text.strip() if price_tag else None
            
            # Rating: Cari p dengan 'Rating:'
            rating_tag = details.find('p', string=lambda s: s and 'Rating:' in s)
            rating = rating_tag.text.strip() if rating_tag else None
            
            # Colors: Cari p dengan 'Colors'
            colors_tag = details.find('p', string=lambda s: s and 'Colors' in s)
            colors = colors_tag.text.strip() if colors_tag else None
            
            # Size: Cari p dengan 'Size:'
            size_tag = details.find('p', string=lambda s: s and 'Size:' in s)
            size = size_tag.text.strip() if size_tag else None
            
            # Gender: Cari p dengan 'Gender:'
            gender_tag = details.find('p', string=lambda s: s and 'Gender:' in s)
            gender = gender_tag.text.strip() if gender_tag else None
            
            if title and price:
                products.append({
                    'Title': title,
                    'Price': price,
                    'Rating': rating,
                    'Colors': colors,
                    'Size': size,
                    'Gender': gender,
                    'timestamp': datetime.now().isoformat()
                })
        return products
    except requests.RequestException as e:
        raise ValueError(f"Error scraping page {page_num}: {str(e)}")
    except Exception as e:
        raise RuntimeError(f"Unexpected error in scraping: {str(e)}")

def extract_data():
    all_products = []
    for page in range(1, 51):
        products = scrape_page(page)
        print(f"Page {page}: Extracted {len(products)} products")
        all_products.extend(products)
    df = pd.DataFrame(all_products)
    print(f"Total raw data: {len(df)} rows")
    return df