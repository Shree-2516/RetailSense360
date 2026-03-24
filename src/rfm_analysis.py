from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

def calculate_rfm(df):
    rfm = df.groupby('customer_id').agg({
        'purchase_frequency_days': 'mean',   # Recency
        'previous_purchases': 'sum',         # Frequency
        'monetary': 'sum'                   # Monetary
    }).reset_index()

    rfm.columns = ['customer_id', 'recency', 'frequency', 'monetary']
    return rfm

def apply_kmeans(rfm):
    scaler = StandardScaler()
    scaled = scaler.fit_transform(rfm[['recency','frequency','monetary']])

    kmeans = KMeans(n_clusters=4, random_state=42)
    rfm['cluster'] = kmeans.fit_predict(scaled)

    return rfm