from .base import *  # noqa

DEBUG = True

ALLOWED_HOSTS = ['*']

# Local memory cache for dev - no Redis dependency required to run locally
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.locmem.LocMemCache',
    }
}

