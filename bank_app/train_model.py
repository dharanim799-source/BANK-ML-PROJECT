"""
train_model.py — Train and save the Bank Marketing Random Forest model
Run: python train_model.py
"""

import pickle
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, classification_report

print("🔧 Training BankPredict AI Model...")

np.random.seed(42)
n = 4000

jobs = ['admin.','blue-collar','entrepreneur','housemaid','management',
        'retired','self-employed','services','student','technician','unemployed']
marital = ['married','single','divorced']
education = ['university.degree','high.school','basic.9y','basic.6y','professional.course','basic.4y']
months = ['jan','feb','mar','apr','may','jun','jul','aug','sep','oct','nov','dec']
days = ['mon','tue','wed','thu','fri']
poutcome = ['nonexistent','failure','success']
contact = ['cellular','telephone']

data = {
    'age': np.random.randint(18, 80, n),
    'job': np.random.choice(jobs, n),
    'marital': np.random.choice(marital, n),
    'education': np.random.choice(education, n),
    'default': np.random.choice(['no','yes','unknown'], n, p=[0.8,0.05,0.15]),
    'housing': np.random.choice(['no','yes'], n),
    'loan': np.random.choice(['no','yes'], n, p=[0.7,0.3]),
    'contact': np.random.choice(contact, n),
    'month': np.random.choice(months, n),
    'day_of_week': np.random.choice(days, n),
    'duration': np.random.randint(0, 900, n),
    'campaign': np.random.randint(1, 15, n),
    'pdays': np.random.choice([999]+list(range(0,30)), n, p=[0.85]+[0.15/30]*30),
    'previous': np.random.randint(0, 7, n),
    'poutcome': np.random.choice(poutcome, n, p=[0.7,0.2,0.1]),
    'emp_var_rate': np.random.uniform(-3.5, 1.5, n),
    'cons_price_idx': np.random.uniform(92, 95, n),
    'cons_conf_idx': np.random.uniform(-51, -26, n),
    'euribor3m': np.random.uniform(0.6, 5.1, n),
    'nr_employed': np.random.uniform(4963, 5228, n),
}

df = pd.DataFrame(data)

# Create realistic target
score = (
    (df['duration'] > 200).astype(int) * 0.4 +
    (df['poutcome'] == 'success').astype(int) * 0.3 +
    (df['job'].isin(['student','retired'])).astype(int) * 0.1 +
    (df['age'] > 60).astype(int) * 0.1 +
    np.random.uniform(0, 0.3, n)
)
df['y'] = (score > 0.45).astype(int)

cat_cols = ['job','marital','education','default','housing','loan','contact','month','day_of_week','poutcome']
encoders = {}
for col in cat_cols:
    le = LabelEncoder()
    df[col+'_enc'] = le.fit_transform(df[col])
    encoders[col] = le

feature_cols = [c for c in df.columns if c not in ['y'] + cat_cols]
X = df[feature_cols]
y = df['y']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
acc = accuracy_score(y_test, y_pred)

print(f"\n✅ Model trained successfully!")
print(f"   Accuracy: {acc*100:.2f}%")
print(f"\n{classification_report(y_test, y_pred)}")

FEATURE_LABELS = {
    'duration': 'Call Duration (sec)',
    'age': 'Age',
    'nr_employed': 'No. Employed',
    'emp_var_rate': 'Emp. Variation Rate',
    'euribor3m': 'Euribor 3m Rate',
    'cons_price_idx': 'Consumer Price Index',
    'cons_conf_idx': 'Consumer Confidence Index',
    'poutcome_enc': 'Previous Outcome',
    'campaign': 'Campaign Contacts',
    'job_enc': 'Job Type',
}

fi = dict(zip(feature_cols, model.feature_importances_))
fi_sorted = sorted(fi.items(), key=lambda x: x[1], reverse=True)[:10]

with open('model.pkl', 'wb') as f:
    pickle.dump({
        'model': model,
        'encoders': encoders,
        'feature_cols': feature_cols,
        'accuracy': acc,
        'feature_importances': fi_sorted,
        'cat_cols': cat_cols,
    }, f)

print("💾 model.pkl saved!")
