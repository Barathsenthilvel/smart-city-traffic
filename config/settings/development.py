"""
Development settings.
"""
from .base import *  # noqa: F401, F403

DEBUG = True

ALLOWED_HOSTS = env.list("ALLOWED_HOSTS", default=["localhost", "127.0.0.1"])  # noqa: F405

# Simpler static storage for local development (no manifest required)
STATICFILES_STORAGE = "django.contrib.staticfiles.storage.StaticFilesStorage"

# Email backend for development
EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"

# Debug toolbar (optional)
try:
    import debug_toolbar  # noqa: F401

    INSTALLED_APPS += ["debug_toolbar"]  # noqa: F405
    MIDDLEWARE.insert(0, "debug_toolbar.middleware.DebugToolbarMiddleware")  # noqa: F405
    INTERNAL_IPS = ["127.0.0.1"]
except ImportError:
    pass

# Relaxed channel layer for local development
CHANNEL_LAYER_BACKEND = env("CHANNEL_LAYER_BACKEND", default="inmemory")  # noqa: F405

if CHANNEL_LAYER_BACKEND == "redis":  # noqa: F405
    CHANNEL_LAYERS = {  # noqa: F405
        "default": {
            "BACKEND": "channels_redis.core.RedisChannelLayer",
            "CONFIG": {
                "hosts": [env("REDIS_URL", default="redis://127.0.0.1:6379/0")],  # noqa: F405
            },
        },
    }
