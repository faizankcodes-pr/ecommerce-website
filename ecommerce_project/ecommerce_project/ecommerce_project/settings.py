"""
Django settings for ecommerce_project.
This file configures the whole project: installed apps, database, templates, etc.
"""

from pathlib import Path

# BASE_DIR points to the root folder of the project
BASE_DIR = Path(__file__).resolve().parent.parent

# SECURITY WARNING: keep this secret in real production use!
SECRET_KEY = 'django-insecure-CHANGE-THIS-KEY-before-real-deployment-123456'

# DEBUG = True shows detailed error pages. Turn this OFF in real production.
DEBUG = True

ALLOWED_HOSTS = ['*']

# Applications used by this project
INSTALLED_APPS = [
    'django.contrib.admin',       # Admin panel
    'django.contrib.auth',        # User login/registration system
    'django.contrib.contenttypes',
    'django.contrib.sessions',    # Needed for the shopping cart (session-based)
    'django.contrib.messages',    # Needed for success/error messages
    'django.contrib.staticfiles', # Needed for CSS/JS files
    'store',                      # Our own app containing all the e-commerce logic
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'ecommerce_project.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],  # Project-wide templates folder (optional)
        'APP_DIRS': True,  # Allows Django to find templates inside each app's "templates" folder
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                # Custom context processor so the cart count shows on every page
                'store.context_processors.cart_count',
            ],
        },
    },
]

WSGI_APPLICATION = 'ecommerce_project.wsgi.application'

# Database configuration - using SQLite (a simple file-based database, no setup needed)
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Password validation rules (Django's built-in security checks)
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
        'OPTIONS': {'min_length': 6}
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

# Static files (CSS, JavaScript, images for the site design)
STATIC_URL = 'static/'
STATICFILES_DIRS = [BASE_DIR / 'static']  # extra global static folder (optional, can be empty)

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Where to send users after login/logout
LOGIN_URL = 'login'
LOGIN_REDIRECT_URL = 'home'
LOGOUT_REDIRECT_URL = 'home'
