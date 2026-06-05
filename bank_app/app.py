from flask import Flask, render_template, request, jsonify
import pickle
import numpy as np
import json

app = Flask(__name__)

# Load model
with open('model.pkl', 'rb') as f:
    data = pickle.load(f)

model = data['model']
encoders = data['encoders']
feature_cols = data['feature_cols']
accuracy = data['accuracy']
feature_importances = data['feature_importances']
cat_cols = data['cat_cols']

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

@app.route('/')
def index():
    model_info = {
        'accuracy': round(accuracy * 100, 2),
        'n_estimators': model.n_estimators,
        'feature_importances': [
            {'feature': FEATURE_LABELS.get(f, f), 'importance': round(float(i)*100, 2)}
            for f, i in feature_importances
        ]
    }
    return render_template('index.html', model_info=model_info)

@app.route('/predict', methods=['POST'])
def predict():
    try:
        form = request.json

        # Encode categoricals
        encoded = {}
        for col in cat_cols:
            val = form.get(col, 'unknown')
            enc = encoders[col]
            if val in enc.classes_:
                encoded[col+'_enc'] = int(enc.transform([val])[0])
            else:
                encoded[col+'_enc'] = 0

        # Build feature vector in exact order
        row = {}
        for fc in feature_cols:
            if fc in encoded:
                row[fc] = encoded[fc]
            else:
                row[fc] = float(form.get(fc, 0))

        import pandas as pd
        X = pd.DataFrame([[row[f] for f in feature_cols]], columns=feature_cols)
        pred = model.predict(X)[0]
        proba = model.predict_proba(X)[0]

        return jsonify({
            'prediction': int(pred),
            'label': 'Will Subscribe' if pred == 1 else 'Will Not Subscribe',
            'confidence': round(float(max(proba)) * 100, 2),
            'subscribe_prob': round(float(proba[1]) * 100, 2),
            'no_subscribe_prob': round(float(proba[0]) * 100, 2),
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/stats')
def stats():
    return jsonify({
        'accuracy': round(accuracy * 100, 2),
        'n_estimators': model.n_estimators,
        'n_features': len(feature_cols),
        'feature_importances': [
            {'feature': FEATURE_LABELS.get(f, f), 'importance': round(float(i)*100, 2)}
            for f, i in feature_importances
        ]
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
