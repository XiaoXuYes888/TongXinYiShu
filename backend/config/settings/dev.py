import os
from pathlib import Path
from datetime import timedelta

BASE_DIR = Path(__file__).resolve().parent.parent.parent

SECRET_KEY = 'django-insecure-childrenartgallery-dev-key-change-in-production'

DEBUG = True

ALLOWED_HOSTS = ['*']

INSTALLED_APPS = [
    'unfold',
    'unfold.contrib.filters',
    'config.admin_apps.CustomAdminConfig',
    'config.apps.CustomAuthConfig',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'rest_framework',
    'corsheaders',
    'django_filters',
    'artworks',
    'courses',
    'users',
    'jobs',
    'siteconfig',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'corsheaders.middleware.CorsMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'config.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'config.wsgi.application'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'yishuguan',
        'USER': 'root',
        'PASSWORD': '123',
        'HOST': '127.0.0.1',
        'PORT': '3306',
        'OPTIONS': {
            'charset': 'utf8mb4',
            'init_command': "SET sql_mode='STRICT_TRANS_TABLES'",
        },
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

LANGUAGE_CODE = 'zh-hans'
TIME_ZONE = 'Asia/Shanghai'
USE_I18N = True
USE_TZ = False

LOCALE_PATHS = [BASE_DIR / 'locale']

STATIC_URL = 'static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
STATICFILES_DIRS = [BASE_DIR / 'static']

MEDIA_URL = 'media/'
MEDIA_ROOT = BASE_DIR / 'media'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

REST_FRAMEWORK = {
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 20,
    'DEFAULT_FILTER_BACKENDS': [
        'django_filters.rest_framework.DjangoFilterBackend',
        'rest_framework.filters.SearchFilter',
        'rest_framework.filters.OrderingFilter',
    ],
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ],
}

SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(days=1),
    'REFRESH_TOKEN_LIFETIME': timedelta(days=7),
    'ROTATE_REFRESH_TOKENS': True,
    'AUTH_HEADER_TYPES': ('Bearer',),
}

CORS_ALLOW_ALL_ORIGINS = True

UNFOLD = {
    'SITE_TITLE': '童心艺术殿',
    'SITE_HEADER': '童心艺术殿',
    'SITE_SUBHEADER': '后台管理中心',
    'SITE_URL': '/',
    'SITE_SYMBOL': 'palette',
    'SITE_LOGO': 'admin/img/logo.svg',
    'SHOW_HISTORY': False,
    'SHOW_VIEW_ON_SITE': False,
    'COLORS': {
        'primary': {
            '50': 'oklch(97.5% .015 230)',
            '100': 'oklch(94.5% .035 230)',
            '200': 'oklch(89.5% .065 230)',
            '300': 'oklch(82% .11 230)',
            '400': 'oklch(71% .17 230)',
            '500': 'oklch(62% .20 230)',
            '600': 'oklch(55% .20 230)',
            '700': 'oklch(48% .18 230)',
            '800': 'oklch(42% .15 230)',
            '900': 'oklch(37% .12 230)',
            '950': 'oklch(28% .10 230)',
        },
    },
    'STYLES': [
        'admin/css/custom.css',
    ],
    'SIDEBAR': {
        'show_search': False,
        'show_all_applications': False,
        'navigation': [
            {
                'title': '仪表盘',
                'separator': True,
                'items': [
                    {
                        'title': '仪表盘',
                        'icon': 'dashboard',
                        'link': '/admin/',
                    },
                ],
            },
            {
                'title': '作品管理',
                'separator': True,
                'items': [
                    {
                        'title': '作品分类',
                        'icon': 'category',
                        'link': '/admin/artworks/category/',
                    },
                    {
                        'title': '全部作品',
                        'icon': 'image',
                        'link': '/admin/artworks/artwork/',
                    },
                ],
            },
            {
                'title': '课程管理',
                'separator': True,
                'items': [
                    {
                        'title': '教师列表',
                        'icon': 'person',
                        'link': '/admin/courses/teacher/',
                    },
                    {
                        'title': '全部课程',
                        'icon': 'school',
                        'link': '/admin/courses/course/',
                    },
                    {
                        'title': '课程安排',
                        'icon': 'schedule',
                        'link': '/admin/courses/courseschedule/',
                    },
                    {
                        'title': '报名记录',
                        'icon': 'how_to_reg',
                        'link': '/admin/courses/enrollment/',
                    },
                ],
            },
            {
                'title': '互动管理',
                'separator': True,
                'items': [
                    {
                        'title': '家长评价',
                        'icon': 'reviews',
                        'link': '/admin/courses/parentreview/',
                    },
                    {
                        'title': '意见反馈',
                        'icon': 'feedback',
                        'link': '/admin/users/feedback/',
                    },
                ],
            },
            {
                'title': '招聘管理',
                'separator': True,
                'items': [
                    {
                        'title': '招聘岗位',
                        'icon': 'work',
                        'link': '/admin/jobs/jobposition/',
                    },
                ],
            },            {
                'title': '系统管理',
                'separator': True,
                'items': [
                    {
                        'title': '站点配置',
                        'icon': 'settings',
                        'link': '/admin/siteconfig/siteconfig/',
                    },
                    {
                        'title': '用户管理',
                        'icon': 'people',
                        'link': '/admin/auth/user/',
                    },
                    {
                        'title': '用户组',
                        'icon': 'group',
                        'link': '/admin/auth/group/',
                    },
                ],
            },
        ],
    },
    'LOGIN': {
        'image': None,
    },
}

CSRF_TRUSTED_ORIGINS = ['http://localhost:3000', 'http://127.0.0.1:3000', 'http://localhost:5173', 'http://127.0.0.1:5173']
