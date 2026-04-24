import pandas as pd
import joblib
import os
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix

# 1. Automatic Path Detection for Mac Desktop
desktop = os.path.expanduser("~/Desktop")
csv_path = os.path.join(desktop, "attack_data.csv")
# Adjust this filename if yours is named 'honeypot_model.pkl'
model_path = os.path.join(desktop, "master_rf_model.pkl")

print(f"--- Loading files from Desktop ---")

try:
    # 2. Load the data and the trained AI Brain
    df = pd.read_csv(csv_path)
    model = joblib.load(model_path)

    # 3. Feature Engineering
    df['time_diff'] = df['unix_time'].diff().fillna(0)
    X = df[['time_diff', 'payload_size']]

    # Ground Truth: Attack = interaction speed < 0.5s
    y_actual = (df['time_diff'] < 0.5).astype(int) 

    # 4. AI Prediction
    y_pred = model.predict(X)

    # 5. Research Results
    print("\n" + "="*35)
    print("📊 FINAL RESEARCH PERFORMANCE METRICS")
    print("="*35)
    print(f"Accuracy:  {accuracy_score(y_actual, y_pred) * 100:.2f}%")
    print(f"Precision: {precision_score(y_actual, y_pred) * 100:.2f}%")
    print(f"Recall:    {recall_score(y_actual, y_pred) * 100:.2f}%")
    print(f"F1-Score:  {f1_score(y_actual, y_pred) * 100:.2f}%")

    print("\n--- CONFUSION MATRIX ---")
    cm = confusion_matrix(y_actual, y_pred)
    print(f"True Negatives (Normal): {cm[0][0]}")
    print(f"False Positives (Mistakes): {cm[0][1]}")
    print(f"False Negatives (Missed): {cm[1][0]}")
    print(f"True Positives (Caught): {cm[1][1]}")
    print("="*35)

except FileNotFoundError as e:
    print(f"❌ Error: Could not find the file. {e}")
except Exception as e:
    print(f"❌ An error occurred: {e}")
