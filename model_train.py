import sqlite3
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib

def train_model():
    # 1. SQL Extraction
    conn = sqlite3.connect('business_data.db')
    df = pd.read_sql_query("SELECT * FROM leads", conn)
    conn.close()

    # 2. ML Preprocessing
    X = df.drop('converted', axis=1)
    y = df['converted']
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

    # 3. Model Training
    model = RandomForestClassifier(n_estimators=100)
    model.fit(X_train, y_train)

    # 4. Save Model
    joblib.dump(model, 'lead_model.pkl')
    print("✅ Model trained and saved as 'lead_model.pkl'. Accuracy:", model.score(X_test, y_test))

if __name__ == "__main__":
    train_model()