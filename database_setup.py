import sqlite3
import pandas as pd
import numpy as np

def setup_database():
    conn = sqlite3.connect('business_data.db')
    cursor = conn.cursor()

    # Create table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS leads (
            id INTEGER PRIMARY KEY,
            page_views INTEGER,
            time_on_site REAL,
            email_clicks INTEGER,
            downloaded_whitepaper INTEGER,
            converted INTEGER
        )
    ''')

    # Generate synthetic data
    np.random.seed(42)
    data_size = 500
    page_views = np.random.randint(1, 20, data_size)
    time_on_site = page_views * np.random.uniform(1, 5, data_size)
    email_clicks = np.random.randint(0, 10, data_size)
    whitepaper = np.random.choice([0, 1], data_size)
    
    # Logic: If they view many pages and click emails, they likely convert (1)
    converted = ((page_views > 10) & (email_clicks > 5)).astype(int)

    df = pd.DataFrame({
        'page_views': page_views,
        'time_on_site': time_on_site,
        'email_clicks': email_clicks,
        'downloaded_whitepaper': whitepaper,
        'converted': converted
    })

    df.to_sql('leads', conn, if_exists='replace', index=False)
    conn.close()
    print("✅ SQL Database 'business_data.db' created with 500 records.")

if __name__ == "__main__":
    setup_database()