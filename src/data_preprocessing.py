import pandas as pd

def load_data(path):
    df = pd.read_csv(path)
    return df

def preprocess(df):
    # 1. Clean data: Remove nulls and duplicates
    df.dropna(inplace=True)
    df.drop_duplicates(inplace=True)
    
    # 2. Standardize Column Names (Convert 'Purchase Amount (USD)' to 'purchase_amount')
    df.columns = df.columns.str.lower().str.replace(' ', '_')
    df = df.rename(columns={'purchase_amount_(usd)': 'purchase_amount'})
    
    # 3. Create 'purchase_frequency_days' (Required for Recency in RFM)
    # This maps text frequency to a numeric value for calculation
    frequency_mapping = {
        'Fortnightly': 14,
        'Weekly': 7,
        'Monthly': 30,
        'Quarterly': 90,
        'Bi-Weekly': 14,
        'Annually': 365,
        'Every 3 Months': 90
    }
    df['purchase_frequency_days'] = df['frequency_of_purchases'].map(frequency_mapping)
    
    # 4. Create Monetary column (Total Value = Count * Amount)
    df['monetary'] = df['previous_purchases'] * df['purchase_amount']
    
    # 5. Handle missing ratings with category median
    df['review_rating'] = df.groupby('category')['review_rating'].transform(lambda x: x.fillna(x.median()))
    
    return df