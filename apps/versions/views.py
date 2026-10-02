from django.shortcuts import render


def index(request):
    releases = [
        {
            "version": "v2.0.0",
            "status": "current",
            "status_label": "current",
            "install": "docker compose up -d",
            "summary": "A ground-up rebuild: AIWAF now runs as a language-agnostic reverse proxy gateway, so it protects any backend - not just Python apps - with zero code changes on your side.",
            "items": [
                "Language-agnostic reverse proxy gateway - works in front of Node.js, PHP, Go, Java, .NET, Ruby, or Python",
                "Docker & Docker Compose orchestration, one command to deploy",
                "Hybrid multi-model pipeline: Random Forest + Autoencoder + IsolationForest",
                "Zero-day detection via autoencoder reconstruction error scoring",
                "Real-time SOC dashboard (Streamlit + Plotly) with live traffic, attack breakdown, and IP threat intel",
                "75+ request features extracted per inspection",
            ],
        },
        {
            "version": "v1.0.0",
            "status": "stable",
            "status_label": "stable",
            "install": "pip install ai-based-waf==1.0.0",
            "summary": "The original release - a Python-only code-level middleware. Still maintained for Flask/FastAPI projects that want an in-process integration instead of a proxy.",
            "items": [
                "Trained on CSIC 2010 dataset - 5 classifier models",
                "Rule-based engine for known signatures",
                "Flask and FastAPI middleware, drop-in with two lines of code",
            ],
        },
        {
            "version": "v3.0.0",
            "status": "dev",
            "status_label": "in development - targeting 2027",
            "install": None,
            "summary": "Adds adaptive learning so the model updates from your own traffic over time, without retraining from scratch.",
            "items": [
                "GeoIP-based rules",
                "Dynamic learning from live traffic",
                "Request fingerprinting",
            ],
        },
    ]

    comparison_rows = [
        ("Rule-based signature engine", True, True, True),
        ("Python code-level middleware", True, False, False),
        ("Language-agnostic reverse proxy", False, True, True),
        ("Docker Compose deployment", False, True, True),
        ("ML classifier (CSIC 2010)", True, True, True),
        ("Hybrid synthetic dataset", False, True, True),
        ("Autoencoder zero-day detection", False, True, True),
        ("IsolationForest anomaly detection", False, True, True),
        ("Real-time SOC dashboard", False, True, True),
        ("Attack type identification", False, True, True),
        ("GeoIP-based rules", False, False, True),
        ("Dynamic learning from live traffic", False, False, True),
        ("Request fingerprinting", False, False, True),
    ]

    return render(request, 'versions/index.html', {
        'releases': releases,
        'comparison_rows': comparison_rows,
    })
