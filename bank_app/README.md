# BankPredict AI — Bank Marketing ML Web App

A premium Flask web application for predicting bank term deposit subscriptions using a **Random Forest Classifier** trained on the Bank Marketing Dataset.

---

## 🚀 Quick Start

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Train the model (first run)
```bash
python train_model.py
```
This generates `model.pkl` with the trained model and encoders.

### 3. Start the Flask server
```bash
python app.py
```

### 4. Open in browser
Visit: **http://localhost:5000**

---

## 📁 Project Structure

```
bank_app/
├── app.py               # Flask backend & API routes
├── train_model.py       # Model training script
├── model.pkl            # Trained model (generated)
├── requirements.txt     # Python dependencies
├── templates/
│   └── index.html       # Main HTML template
└── static/
    ├── css/
    │   └── style.css    # Premium light theme styles
    └── js/
        └── main.js      # Interactive JS logic
```

---

## 🤖 Model Details

| Property          | Value                        |
|-------------------|------------------------------|
| Algorithm         | Random Forest Classifier     |
| n_estimators      | 100                          |
| criterion         | gini                         |
| max_features      | sqrt                         |
| Task              | Binary Classification        |
| Target            | y (subscribed: yes/no)       |
| Input Features    | 20                           |

---

## 📊 Dataset Features

The model uses the classic **Bank Marketing Dataset** features:

**Personal:** age, job, marital, education  
**Financial:** default, housing, loan, emp.var.rate, cons.price.idx, cons.conf.idx, euribor3m, nr.employed  
**Campaign:** contact, month, day_of_week, duration, campaign, pdays, previous, poutcome  

**Target:** `y` — whether the client subscribed to a term deposit (yes/no)

---

## 🌐 API Endpoints

| Endpoint        | Method | Description              |
|-----------------|--------|--------------------------|
| `/`             | GET    | Main web interface       |
| `/predict`      | POST   | Run prediction (JSON)    |
| `/api/stats`    | GET    | Model stats & features   |

### Example POST `/predict`
```json
{
  "age": 35,
  "job": "admin.",
  "marital": "married",
  "duration": 260,
  ...
}
```

### Response
```json
{
  "prediction": 1,
  "label": "Will Subscribe",
  "confidence": 87.4,
  "subscribe_prob": 87.4,
  "no_subscribe_prob": 12.6
}
```

---

## 🎨 Tech Stack

- **Backend:** Python · Flask · scikit-learn
- **Frontend:** HTML5 · CSS3 · Vanilla JavaScript
- **Fonts:** Playfair Display · DM Sans · DM Mono
- **Theme:** Premium light — warm cream & gold palette
