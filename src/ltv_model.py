from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
import joblib

def train_ltv(df):
    features = df[['age', 'review_rating', 'previous_purchases']]
    
    df['ltv'] = df['previous_purchases'] * df['purchase_amount']
    
    target = df['ltv']

    X_train, X_test, y_train, y_test = train_test_split(features, target, test_size=0.2)

    model = RandomForestRegressor()
    model.fit(X_train, y_train)

    joblib.dump(model, 'models/ltv_model.pkl')

    return model