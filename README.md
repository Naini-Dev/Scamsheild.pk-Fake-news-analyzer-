# ScamShield PK

ScamShield PK is a Streamlit application that combines:

- A multilingual rule-based scam-message analyzer for English, Roman Urdu, and Urdu.
- An AI-powered fake-news analyzer using TF-IDF and Logistic Regression.
- Local analysis history for both analyzers.
- Model metrics, confusion-matrix visualization, and a retrain interface.

## Run the app

```powershell
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Retrain the fake-news model

Open **Fake News Analyzer → Dataset & Training → Train / Retrain Model Now**.
The training pipeline reads `data/news.csv`, creates an 80/20 stratified split,
fits TF-IDF on the training portion only, trains Logistic Regression, and saves
artifacts in `fake_news/model/`.

## Responsible use

Predictions are awareness-support estimates, not independent fact checks or
proof that news is true or false. Verify important claims through trusted
organizations and official sources.
"/>


</div>

