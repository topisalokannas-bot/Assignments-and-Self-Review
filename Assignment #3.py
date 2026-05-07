Author: Topi Salokannas
INSTALLED_APPS = [
    'polls',
]
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
    }
}
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'djangodb',
        'USER': 'django_user',
        'PASSWORD': 'password',
        'HOST': 'localhost',
        'PORT': '',
    }
}
ALLOWED_HOSTS = ["your_public_ip"]
ALLOWED_HOSTS = ["20.10.55.200"]

