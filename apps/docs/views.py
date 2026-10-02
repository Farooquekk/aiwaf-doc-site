from django.shortcuts import render


def index(request):
    context = {
        'active': 'index',
        'next': {'url': '/docs/quickstart/', 'label': 'Quickstart'},
    }
    return render(request, 'docs/index.html', context)


def quickstart(request):
    context = {
        'active': 'quickstart',
        'prev': {'url': '/docs/', 'label': 'Overview'},
        'next': {'url': '/docs/docker/', 'label': 'Docker deployment'},
    }
    return render(request, 'docs/quickstart.html', context)


def docker_guide(request):
    context = {
        'active': 'docker',
        'prev': {'url': '/docs/quickstart/', 'label': 'Quickstart'},
        'next': {'url': '/docs/flask/', 'label': 'Flask guide (v1)'},
    }
    return render(request, 'docs/docker.html', context)


def flask_guide(request):
    context = {
        'active': 'flask',
        'prev': {'url': '/docs/docker/', 'label': 'Docker deployment'},
        'next': {'url': '/docs/django/', 'label': 'Django guide'},
    }
    return render(request, 'docs/flask.html', context)


def django_guide(request):
    context = {
        'active': 'django',
        'prev': {'url': '/docs/flask/', 'label': 'Flask guide'},
        'next': {'url': '/docs/fastapi/', 'label': 'FastAPI guide'},
    }
    return render(request, 'docs/django.html', context)


def fastapi_guide(request):
    context = {
        'active': 'fastapi',
        'prev': {'url': '/docs/django/', 'label': 'Django guide'},
        'next': {'url': '/docs/configuration/', 'label': 'Configuration'},
    }
    return render(request, 'docs/fastapi.html', context)


def configuration(request):
    context = {
        'active': 'configuration',
        'prev': {'url': '/docs/fastapi/', 'label': 'FastAPI guide'},
        'next': {'url': '/docs/attacks/', 'label': 'Attack coverage'},
    }
    return render(request, 'docs/configuration.html', context)


def attacks(request):
    coverage = [
        ("SQL Injection", "Rule engine + ML classifier", True, True),
        ("Cross-Site Scripting (XSS)", "Rule engine + ML classifier", True, True),
        ("Command Injection", "Rule engine", True, True),
        ("Path Traversal", "Rule engine", True, True),
        ("SSRF", "Rule engine", False, True),
        ("Log4Shell-style injection", "Rule engine", False, True),
        ("XXE", "Rule engine", False, True),
        ("JWT tampering", "Protocol validation", False, True),
        ("GraphQL abuse", "Schema validation", False, True),
        ("REST payload anomalies", "Schema validation + ML", False, True),
        ("CSRF", "Rule engine", True, True),
        ("Unknown / zero-day patterns", "Autoencoder + IsolationForest anomaly detection", False, True),
    ]
    context = {
        'active': 'attacks',
        'prev': {'url': '/docs/configuration/', 'label': 'Configuration'},
        'coverage': coverage,
    }
    return render(request, 'docs/attacks.html', context)