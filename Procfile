web: gunicorn config.wsgi:application --bind 0.0.0.0:$PORT
release: python manage.py migrate --settings=config.settings.production && python manage.py seed_blog --settings=config.settings.production
