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


<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="900" viewBox="0 0 1200 900">
  <defs>
    <linearGradient id="body" x2="0" y2="1">
      <stop offset="0" stop-color="#d5b98c"/>
      <stop offset="1" stop-color="#806044"/>
    </linearGradient>
    <linearGradient id="screen" x2="0" y2="1">
      <stop offset="0" stop-color="#102d29"/>
      <stop offset="1" stop-color="#061714"/>
    </linearGradient>
    <linearGradient id="wood" x2="0" y2="1">
      <stop stop-color="#a87546"/>
      <stop offset="1" stop-color="#54351f"/>
    </linearGradient>
    <filter id="glow">
      <feGaussianBlur stdDeviation="4" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
    <pattern id="scanlines" width="4" height="6" patternUnits="userSpaceOnUse">
      <rect width="4" height="2" fill="#ffffff" opacity=".045"/>
    </pattern>
  </defs>

  <!-- Background -->
  <rect width="1200" height="900" fill="#101414"/>
  <circle cx="600" cy="400" r="420" fill="#183b31" opacity=".15"/>

  <!-- Antennas -->
  <g stroke="#c6b18c" stroke-width="12" stroke-linecap="round" fill="none">
    <path d="M540 165 L425 35"/>
    <path d="M660 165 L775 35"/>
  </g>
  <g fill="#d7c5a3">
    <circle cx="425" cy="35" r="12"/>
    <circle cx="775" cy="35" r="12"/>
  </g>

  <!-- TV body -->
  <rect x="95" y="155" width="1010" height="650" rx="75"
        fill="#000" opacity=".5" transform="translate(0 15)"/>
  <rect x="95" y="145" width="1010" height="650" rx="75"
        fill="url(#body)" stroke="#e1c69c" stroke-width="9"/>

  <!-- Decorative body lines -->
  <rect x="115" y="165" width="970" height="610" rx="58"
        fill="none" stroke="#674a30" stroke-width="5"/>

  <!-- Screen frame -->
  <rect x="145" y="205" width="675" height="530" rx="48"
        fill="#36271e" stroke="#60452e" stroke-width="13"/>
  <rect x="166" y="226" width="633" height="488" rx="36"
        fill="url(#screen)" stroke="#202c24" stroke-width="8"/>

  <!-- Screen glow -->
  <rect x="177" y="237" width="611" height="466" rx="29"
        fill="none" stroke="#76e6a0" stroke-width="2" opacity=".5"/>

  <!-- Scanlines -->
  <rect x="177" y="237" width="611" height="466" rx="29"
        fill="url(#scanlines)"/>

  <!-- Screen content -->
  <g font-family="monospace" fill="#8dffae">
    <text x="205" y="280" font-size="19" filter="url(#glow)">
      NAINI-DEV // SYSTEM ONLINE
    </text>
    <path d="M205 295 H755" stroke="#64d98b" opacity=".7"/>

    <text x="205" y="345" font-size="37" font-weight="bold"
          filter="url(#glow)">HELLO, I'M NAINI!</text>

    <text x="205" y="385" font-size="19">
      COMPUTER SCIENCE STUDENT
    </text>
    <text x="205" y="418" font-size="19">
      MERN STACK DEVELOPER
    </text>
    <text x="205" y="451" font-size="19">
      AI &amp; ROBOTICS ENTHUSIAST
    </text>

    <path d="M205 473 H755" stroke="#64d98b" opacity=".6"/>

    <text x="205" y="512" font-size="20" font-weight="bold">
      &gt; FEATURED PROJECTS
    </text>
    <text x="205" y="547" font-size="16">
      01. ScamShield.pk
    </text>
    <text x="205" y="577" font-size="16">
      02. My Boutique
    </text>
    <text x="205" y="607" font-size="16">
      03. Weather App
    </text>
    <text x="205" y="637" font-size="16">
      04. Functional Web
    </text>

    <text x="205" y="680" font-size="15" filter="url(#glow)">
      &gt; BUILDING THE FUTURE_
    </text>
  </g>

  <!-- Speaker panel -->
  <rect x="850" y="235" width="220" height="260" rx="25"
        fill="#49321f" stroke="#765537" stroke-width="7"/>
  <g fill="#211b17">
    <circle cx="880" cy="270" r="6"/>
    <circle cx="910" cy="270" r="6"/>
    <circle cx="940" cy="270" r="6"/>
    <circle cx="970" cy="270" r="6"/>
    <circle cx="1000" cy="270" r="6"/>
    <circle cx="1030" cy="270" r="6"/>

    <circle cx="880" cy="305" r="6"/>
    <circle cx="910" cy="305" r="6"/>
    <circle cx="940" cy="305" r="6"/>
    <circle cx="970" cy="305" r="6"/>
    <circle cx="1000" cy="305" r="6"/>
    <circle cx="1030" cy="305" r="6"/>

    <circle cx="880" cy="340" r="6"/>
    <circle cx="910" cy="340" r="6"/>
    <circle cx="940" cy="340" r="6"/>
    <circle cx="970" cy="340" r="6"/>
    <circle cx="1000" cy="340" r="6"/>
    <circle cx="1030" cy="340" r="6"/>

    <circle cx="880" cy="375" r="6"/>
    <circle cx="910" cy="375" r="6"/>
    <circle cx="940" cy="375" r="6"/>
    <circle cx="970" cy="375" r="6"/>
    <circle cx="1000" cy="375" r="6"/>
    <circle cx="1030" cy="375" r="6"/>

    <circle cx="880" cy="410" r="6"/>
    <circle cx="910" cy="410" r="6"/>
    <circle cx="940" cy="410" r="6"/>
    <circle cx="970" cy="410" r="6"/>
    <circle cx="1000" cy="410" r="6"/>
    <circle cx="1030" cy="410" r="6"/>

    <circle cx="880" cy="445" r="6"/>
    <circle cx="910" cy="445" r="6"/>
    <circle cx="940" cy="445" r="6"/>
    <circle cx="970" cy="445" r="6"/>
    <circle cx="1000" cy="445" r="6"/>
    <circle cx="1030" cy="445" r="6"/>
  </g>

  <!-- Control knobs -->
  <g>
    <circle cx="905" cy="565" r="48" fill="#68472b" stroke="#d2b38a" stroke-width="7"/>
    <circle cx="905" cy="565" r="29" fill="#c5a477" stroke="#51351f" stroke-width="5"/>
    <path d="M905 565 L905 542" stroke="#49301d" stroke-width="7" stroke-linecap="round"/>

    <circle cx="1020" cy="565" r="35" fill="#68472b" stroke="#d2b38a" stroke-width="7"/>
    <circle cx="1020" cy="565" r="20" fill="#c5a477"/>
    <path d="M1020 565 L1033 552" stroke="#49301d" stroke-width="6" stroke-linecap="round"/>
  </g>

  <!-- Channel labels -->
  <g font-family="monospace" fill="#f3d6a7" font-size="15" text-anchor="middle">
    <text x="905" y="640">VOLUME</text>
    <text x="1020" y="640">TUNING</text>
  </g>

  <!-- TV brand -->
  <text x="590" y="767" font-family="monospace" font-size="23"
        fill="#f1d2a1" text-anchor="middle" letter-spacing="7">
    NAINI • RETRO VISION
  </text>

  <!-- TV legs -->
  <path d="M260 795 L225 850 H355 L340 795" fill="#765537" stroke="#c5a477" stroke-width="6"/>
  <path d="M860 795 L845 850 H975 L940 795" fill="#765537" stroke="#c5a477" stroke-width="6"/>

  <!-- Footer -->
  <text x="600" y="885" fill="#8dffae" font-family="monospace"
        font-size="15" text-anchor="middle" letter-spacing="3">
    INSERT COFFEE • WRITE CODE • REPEAT
  </text>
</svg>


</div>

<div align="center">

<img src="./retro-tv.svg" width="100%" alt="Naini Retro TV"/>

# 📺 WELCOME TO MY DIGITAL WORLD

**Computer Science Student | MERN Stack Developer | AI & Robotics Enthusiast**

Building practical projects and exploring smarter development workflows.

---

### 🕹️ MY PROJECTS

| Project | Description |
|---|---|
| [ScamShield.pk](https://github.com/Naini-Dev/Scamsheild.pk-Fake-news-analyzer-) | Fake News Analyzer |
| [My Boutique](https://github.com/Naini-Dev/myboutique) | Boutique Website |
| [Weather App](https://github.com/Naini-Dev/weatherapp) | Weather Application |
| [Functional Web](https://github.com/Naini-Dev/functionalweb) | Web Development |

### 💻 TECH STACK

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![PHP](https://img.shields.io/badge/PHP-777BB4?style=for-the-badge&logo=php&logoColor=white)

### 📡 GITHUB ACTIVITY

![GitHub Stats](https://github-readme-stats.vercel.app/api?username=naini-dev&show_icons=true&theme=merko&hide_border=true)

![GitHub Streak](https://streak-stats.demolab.com?user=naini-dev&theme=merko&hide_border=true)

### 🌐 FIND ME

[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github)](https://github.com/naini-dev)

---

*📺 RETRO VISION • EST. 2026 • MADE WITH CODE & CREATIVITY*

</div>

