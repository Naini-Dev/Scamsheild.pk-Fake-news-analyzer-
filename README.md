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

<!-- ========================================= -->
<!--       NAINI-DEV | RETRO TV README         -->
<!-- ========================================= -->

<div align="center">

<!-- RETRO TV -->
<img width="100%" src="https://www.gitskins.com/api/section/tv-set?username=naini-dev&mode=dark" />

<!-- ABOUT CHANNEL -->
<img width="100%" src="https://www.gitskins.com/api/section/tv-about?username=naini-dev&mode=dark" />

<!-- PROJECTS CHANNEL -->
<img width="100%" src="https://www.gitskins.com/api/section/tv-list?username=naini-dev&mode=dark" />

</div>

<p align="center">
  <a href="https://github.com/Naini-Dev/Scamsheild.pk-Fake-news-analyzer-">ScamShield</a> ·
  <a href="https://github.com/Naini-Dev/myboutique">My Boutique</a> ·
  <a href="https://github.com/Naini-Dev/contact-form1">Contact Form</a> ·
  <a href="https://github.com/Naini-Dev/contact-us-page">Contact Us</a> ·
  <a href="https://github.com/Naini-Dev/functionalweb">Functional Web</a> ·
  <a href="https://github.com/Naini-Dev/weatherapp">Weather App</a>
</p>

<div align="center">

<!-- TECH STACK CHANNEL -->
<img width="100%" src="https://www.gitskins.com/api/section/tv-stack?username=naini-dev&mode=dark" />

<!-- CONTRIBUTIONS CHANNEL -->
<img width="100%" src="https://www.gitskins.com/api/section/tv-log?username=naini-dev&mode=dark" />

<br/>

### 📡 CONNECT WITH ME

<a href="https://github.com/naini-dev">
  <img src="https://img.shields.io/badge/GitHub-111111?style=for-the-badge&logo=github&logoColor=white"/>
</a>

<br/><br/>

<sub>📺 RETRO TV • BUILT WITH CODE & CREATIVITY • EST. 2026</sub>

</div>
