import datetime
import os
from pathlib import Path

from django.contrib import messages

BASE_DIR = Path(__file__).resolve().parent.parent.parent

INSTALLED_APPS = [
    # ``mcp_server`` registers tools in its ``ready()``. ``tosti.ready()``
    # stamps per-tool annotations on top of that registration, so it must
    # run AFTER mcp_server — hence mcp_server is listed first.
    "mcp_server",
    "tosti",
    "django.contrib.admin",
    "django.contrib.admindocs",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "django.contrib.sites",
    "constance",
    "constance.backends.database",
    "djangosaml2",
    "django_bootstrap5",
    "tinymce",
    "fontawesomefree",
    "django_celery_beat",
    "autocompletefilter",
    "import_export",
    "guardian",
    "rest_framework",
    "django_filters",
    "drf_spectacular",
    "rangefilter",
    "announcements",
    "users",
    "qualifications",
    "venues",
    "associations",
    "borrel",
    "thaliedje",
    "transactions",
    "orders",
    "silvasoft",
    "status_screen",
    "oauth2_provider",
    "corsheaders",
    "csp",
    "yivi",
    "age",
    "fridges",
    "tampon",
    "wrapped",
]

AUTH_USER_MODEL = "users.User"

ANONYMOUS_USER_NAME = None

GUARDIAN_RAISE_403 = True

AUTHENTICATION_BACKENDS = (
    "django.contrib.auth.backends.ModelBackend",  # default
    "djangosaml2.backends.Saml2Backend",
    "guardian.backends.ObjectPermissionBackend",
)

MIDDLEWARE = [
    # Must be first: short-circuits /live and /ready before ALLOWED_HOSTS is enforced.
    "tosti.middleware.HealthCheckMiddleware",
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "corsheaders.middleware.CorsMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    "django.contrib.admindocs.middleware.XViewMiddleware",
    "djangosaml2.middleware.SamlSessionMiddleware",
    "csp.middleware.CSPMiddleware",
    "announcements.middleware.ClosedAnnouncementsMiddleware",
    "announcements.middleware.AppAnnouncementMiddleware",
    "tosti.middleware.RequestMetricsMiddleware",
    "tosti.middleware.MCPLandingMiddleware",
]

ROOT_URLCONF = "tosti.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                "tosti.context_processors.footer_credits",
                "tosti.context_processors.minimum_registered_age",
            ],
        },
    },
]

WSGI_APPLICATION = "tosti.wsgi.application"

# Password validation
# https://docs.djangoproject.com/en/3.2/ref/settings/#auth-password-validators

AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.CommonPasswordValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.NumericPasswordValidator",
    },
]

# Default primary key field type
# https://docs.djangoproject.com/en/3.2/ref/settings/#default-auto-field

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# Internationalization
# https://docs.djangoproject.com/en/3.2/topics/i18n/

LANGUAGE_CODE = "en-us"

TIME_ZONE = "Europe/Amsterdam"

USE_I18N = True

USE_L10N = True

USE_TZ = True

# REST FRAMEWORK
REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": (
        "rest_framework.authentication.SessionAuthentication",
        "rest_framework.authentication.TokenAuthentication",
        "tosti.api.authentication.TostiOAuth2Authentication",
    ),
    "DEFAULT_PAGINATION_CLASS": "rest_framework.pagination.LimitOffsetPagination",
    "DEFAULT_VERSIONING_CLASS": "rest_framework.versioning.URLPathVersioning",
    "DEFAULT_SCHEMA_CLASS": "drf_spectacular.openapi.AutoSchema",
}

# OpenAPI schema (drf-spectacular)
SPECTACULAR_SETTINGS = {
    "TITLE": "TOSTI API",
    "DESCRIPTION": "Tartarus Order System for Take-away Items",
    "VERSION": "1.0.0",
    "SERVE_INCLUDE_SCHEMA": False,
    "SCHEMA_PATH_PREFIX": r"/api/v[0-9]+",
    # OAuth2 settings for the django-oauth-toolkit extension.
    "OAUTH2_FLOWS": ["implicit"],
    "OAUTH2_AUTHORIZATION_URL": "/oauth/authorize/",
    "OAUTH2_TOKEN_URL": "/oauth/token/",
    "OAUTH2_REFRESH_URL": None,
    "OAUTH2_SCOPES": None,  # Auto-populated from oauth2_provider's scope backend.
}

# MCP server (Model Context Protocol) — exposes a subset of the API as
# LLM-callable tools. Auth piggybacks on the existing OAuth2 / session stack.
DJANGO_MCP_ENDPOINT = "mcp"

# Absolute base URL used to build MCP ``serverInfo`` icon URLs so they
# resolve directly without going through the ``/favicon.ico`` redirect.
# Overridden per environment in production.py / development.py.
TOSTI_CANONICAL_URL = "https://tosti.science.ru.nl"
# OAuth2 must come first so DRF returns a 401 with a Bearer ``WWW-Authenticate``
# header for unauthenticated requests — the standard signal for OAuth-aware
# clients (and what RFC 9728 + the MCP spec expect). ``TostiOAuth2Authentication``
# extends the library's RFC 9728 variant so the challenge already carries the
# ``resource_metadata`` pointer, no middleware rewrite needed.
# SessionAuthentication handles browser-flow access for users who arrive via a
# normal Django login.
DJANGO_MCP_AUTHENTICATION_CLASSES = [
    "tosti.api.authentication.TostiOAuth2Authentication",
    "rest_framework.authentication.SessionAuthentication",
]

# CORS
CORS_ORIGIN_ALLOW_ALL = True
CORS_URLS_REGEX = r"^/(?:api|user/oauth)/.*"

DATA_UPLOAD_MAX_NUMBER_FIELDS = 100000

# OAUTH
OAUTH2_PROVIDER = {
    "ALLOWED_REDIRECT_URI_SCHEMES": ["https", "nu.thalia"],
    # Route scope discovery/authorization through TOSTI's scopes backend so
    # dynamically-registered MCP clients can only request the public subset of
    # ``SCOPES``. Restricted scopes stay available for maintainer-provisioned
    # confidential clients. See ``tosti.scopes``.
    "SCOPES_BACKEND_CLASS": "tosti.scopes.TostiScopes",
    "SCOPES": {
        "read": "Authenticated read access to the website",
        "write": "Authenticated write access to the website",
        "orders:order": "Place orders on your behalf",
        "orders:manage": "Manage orders on your behalf",
        "thaliedje:request": "Request songs on your behalf",
        "thaliedje:manage": "Manage music players on your behalf",
        "transactions:write": "Create transactions",
    },
    # Scopes reserved for applications a maintainer provisioned by hand in the
    # admin (``registration_source="manual"``). DCR-registered MCP clients
    # can't request these and they are omitted from RFC 8414 discovery — the
    # authorization server still knows about them (see ``SCOPES``), but only
    # trusted confidential clients get to ask for them. The public counterparts
    # (``read``, ``write``, ``orders:order``, ``thaliedje:request``) let a user
    # act on their own behalf; the restricted ones are for administrative /
    # back-office integrations (staff shift management, POS transaction
    # creation, music-player admin).
    "RESTRICTED_SCOPES": [
        "orders:manage",
        "thaliedje:manage",
        "transactions:write",
    ],
    # RFC 8414 issuer identifier. Also feeds the RFC 9207 ``iss`` authorization-
    # response parameter and the RFC 9728 ``authorization_servers`` list, so
    # setting it once here keeps every discovery surface consistent regardless
    # of the request URL (X-Forwarded-Host quirks, dev vs prod, etc.).
    "OIDC_ISS_ENDPOINT": TOSTI_CANONICAL_URL,
    # RFC 7591/7592 Dynamic Client Registration. Kept anonymous so MCP clients
    # (Claude Desktop, etc.) can self-register on first connect, with a per-IP
    # rate limit to protect the Application table.
    "DCR_ENABLED": True,
    "DCR_REGISTRATION_PERMISSION_CLASSES": (
        "tosti.oauth_discovery.RateLimitedAnonymousDCRPermission",
    ),
    # Advertise every token-endpoint auth method the library accepts. DCR
    # clients pick one per registration (public MCP clients pick ``none`` +
    # PKCE; maintainer-issued confidential clients use ``client_secret_basic``).
    "OAUTH2_TOKEN_ENDPOINT_AUTH_METHODS_SUPPORTED": [
        "none",
        "client_secret_basic",
        "client_secret_post",
    ],
    # Only advertise the flow we actually support publicly. Implicit and
    # password are deprecated by OAuth 2.1 / RFC 9700 (also gated below);
    # client_credentials is a maintainer-issued exception provisioned out of
    # band, not a public capability.
    "OAUTH2_GRANT_TYPES_SUPPORTED": ["authorization_code", "refresh_token"],
    "OAUTH2_RESPONSE_TYPES_SUPPORTED": ["code"],
    # Human-readable fields advertised in the RFC 9728 protected-resource
    # metadata document.
    "OAUTH2_PROTECTED_RESOURCE_NAME": "TOSTI",
    # RFC 9700 (OAuth 2.0 Security Best Current Practice) compliance gates.
    # Enabling these enforces the RFC 9700 recommendations; they all default to
    # False in the library and will flip to True in 4.0. Turning them on now
    # silences the deprecation warnings and matches what discovery advertises.
    "COMPLIANT_BCP_RFC9700_IMPLICIT_GRANT": True,
    "COMPLIANT_BCP_RFC9700_PASSWORD_GRANT": True,
    "COMPLIANT_BCP_RFC9700_PKCE_METHOD": True,
    "COMPLIANT_BCP_RFC9700_ACCESS_TOKEN_TRANSPORT": True,
    "COMPLIANT_BCP_RFC9700_AUTHZ_RESPONSE_ISS": True,
    "COMPLIANT_BCP_RFC9700_TOKEN_STORAGE": True,
    # Revoke the whole refresh-token family on replay of any member of it (RFC
    # 9700 §4.14.2). Guards against a stolen refresh token being usable.
    "REFRESH_TOKEN_REUSE_PROTECTION": True,
    # Config-validation gates: promote non-compliant deploy-check messages
    # from Warning to Error so bad configs can't ship.
    "COMPLIANT_BCP_RFC9700_REFRESH_TOKEN": True,
    "COMPLIANT_BCP_RFC9700_REDIRECT_URI_SCHEME": True,
    "COMPLIANT_BCP_RFC9700_REDIRECT_URI_MATCHING": True,
    "COMPLIANT_BCP_RFC9700_PKCE_REQUIRED": True,
}
OAUTH2_PROVIDER_APPLICATION_MODEL = "oauth2_provider.Application"

LOGIN_URL = "/login/"
LOGIN_REDIRECT_URL = "/"
LOGOUT_REDIRECT_URL = "/"

# Messages
MESSAGE_TAGS = {
    messages.DEBUG: "alert-info info",
    messages.INFO: "alert-info info",
    messages.SUCCESS: "alert-success success",
    messages.WARNING: "alert-warning warning",
    messages.ERROR: "alert-danger danger",
}

# Content-Security-Policy. Spotify album art + a couple of CDN scripts.
# Inline scripts/styles are allowed because templates use onclick= handlers
# and inline <script> blocks; migrating to nonces is a separate project.
CONTENT_SECURITY_POLICY = {
    "DIRECTIVES": {
        "default-src": ["'self'"],
        # Vue's global build compiles in-template expressions via new Function(),
        # which needs 'unsafe-eval'. Switching to the runtime-only build would
        # require pre-compiled render functions (i.e. a build step).
        "script-src": ["'self'", "'unsafe-inline'", "'unsafe-eval'"],
        "style-src": ["'self'", "'unsafe-inline'"],
        "font-src": ["'self'", "data:"],
        "img-src": ["'self'", "data:", "https://i.scdn.co"],
        "connect-src": ["'self'"],
        "frame-ancestors": ["'none'"],
        "base-uri": ["'self'"],
        # Spotify is necessary for the redirect in the admin view where we retrieve OAuth credentials.
        "form-action": ["'self'", "https://accounts.spotify.com"],
    },
}

CONSTANCE_BACKEND = "constance.backends.database.DatabaseBackend"

CONSTANCE_CONFIG = {
    "FOOTER_CREDITS_TEXT": (
        "TOSTI - Tartarus Order System for Take-away Items",
        "Text to display in the footer credits",
        str,
    ),
    "CLEANING_SCHEME_URL": ("", "URL to the cleaning scheme to be accepted when submitting a borrel form", str),
    "SILVASOFT_API_URL": ("https://rest-api.silvasoft.nl/rest/", "Endpoint for Silvasoft API", str),
    "SILVASOFT_USERNAME": ("", "Username for Silvasoft integration", str),
    "SILVASOFT_API_KEY": ("", "API key for Silvasoft integration", str),
    "BORREL_SEND_BORREL_RESERVATION_REQUEST_EMAILS_TO": (
        "noreply@example.com",
        "Where to send borrel reservation request notifications to (e-mail address)",
        str,
    ),
    "VENUES_SEND_RESERVATION_REQUEST_EMAILS_TO": (
        "noreply@example.com, noreply@example.com",
        "Where to send venue reservation request notifications to (e-mail address), enter multiple addresses by using "
        "a comma (,)",
        str,
    ),
    "SHIFTS_DEFAULT_MAX_ORDERS_TOTAL": (70, "Default maximum number of orders per shift", int),
    "THALIEDJE_HOLIDAY_ACTIVE": (
        False,
        "If enabled, the player will not start playing automatically at the start of the day",
        bool,
    ),
    "THALIEDJE_START_PLAYER_URI": ("", "URI to start playing when the player starts automatically.", str),
    "THALIEDJE_MAX_SONG_REQUESTS_PER_HOUR": (
        10,
        "Maximum number of song requests per hour before a user is blacklisted",
        int,
    ),
    "STATISTICS_BORREL_CATEGORY": (
        0,
        "The object ID of the Category of Borrel products to show on the statistics screen.",
        int,
    ),
    "FRIDGE_REQUIRE_DAILY_OPENING": (
        False,
        "If enabled, every day the fridge needs to be openend at least once by a person with open_always permissions, "
        "to be able to open it again.",
        bool,
    ),
    "WRAPPED_SHOW_FROM": (
        datetime.date(2026, 12, 7),
        "First day TOSTI Wrapped is shown. It looks back at the year (see below) this day falls in.",
        datetime.date,
    ),
    "WRAPPED_SHOW_UNTIL": (
        datetime.date(2027, 1, 1),
        "Last day TOSTI Wrapped is shown.",
        datetime.date,
    ),
    "WRAPPED_YEAR_START_MONTH": (
        1,
        "Month the year TOSTI Wrapped looks back at starts in: 1 for calendar years (e.g. 2026), 9 for lecture years "
        "(e.g. 2026/2027, from September until August).",
        int,
    ),
    "WRAPPED_PERSONAL_FROM": (
        datetime.date(2027, 1, 1),
        "TOSTI Wrapped only shows all personal slides for years starting on or after this day. Earlier years only get "
        "the TOSTI personality, as there isn't enough personal data of them.",
        datetime.date,
    ),
    "WRAPPED_PERSONAL_DATA_SINCE": (
        datetime.date(2026, 9, 18),
        "First day of complete personal data. Personal statistics in TOSTI Wrapped of the year this day falls in only "
        "count from this day.",
        datetime.date,
    ),
    "WRAPPED_BORREL_DRINK_CATEGORIES": (
        "",
        "Comma-separated object IDs of the Categories of Borrel products (e.g. beer and wine) TOSTI Wrapped shows as "
        "drinks poured. Empty means the statistics category above.",
        str,
    ),
}

CONSTANCE_CONFIG_FIELDSETS = {
    "General settings": (
        "FOOTER_CREDITS_TEXT",
        "CLEANING_SCHEME_URL",
        "STATISTICS_BORREL_CATEGORY",
    ),
    "Silvasoft settings": (
        "SILVASOFT_API_URL",
        "SILVASOFT_USERNAME",
        "SILVASOFT_API_KEY",
    ),
    "E-mail settings": (
        "BORREL_SEND_BORREL_RESERVATION_REQUEST_EMAILS_TO",
        "VENUES_SEND_RESERVATION_REQUEST_EMAILS_TO",
    ),
    "Shifts settings": ("SHIFTS_DEFAULT_MAX_ORDERS_TOTAL",),
    "Thaliedje settings": (
        "THALIEDJE_HOLIDAY_ACTIVE",
        "THALIEDJE_START_PLAYER_URI",
        "THALIEDJE_MAX_SONG_REQUESTS_PER_HOUR",
    ),
    "Fridge settings": ("FRIDGE_REQUIRE_DAILY_OPENING",),
    "TOSTI Wrapped settings": (
        "WRAPPED_SHOW_FROM",
        "WRAPPED_SHOW_UNTIL",
        "WRAPPED_YEAR_START_MONTH",
        "WRAPPED_PERSONAL_FROM",
        "WRAPPED_PERSONAL_DATA_SINCE",
        "WRAPPED_BORREL_DRINK_CATEGORIES",
    ),
}

# Sites app
SITE_ID = 1

AGE_VERIFICATION_MINIMUM_AGE_MAPPING = {
    "pbdf.gemeente.personalData.over18": 18,
    "pbdf.pbdf.idin.over18": 18,
    "pbdf.pbdf.ageLimits.over18": 18,
}

AGE_VERIFICATION_USERNAME_ATTRIBUTE = "pbdf.pbdf.surfnet-2.id"
AGE_VERIFICATION_INSTITUTE_ATTRIBUTE = "pbdf.pbdf.surfnet-2.institute"
AGE_VERIFICATION_INSTITUTE_VALUE = "ru.nl"

YIVI_SERVER_URL = os.environ.get("YIVI_SERVER_URL")
YIVI_SERVER_TOKEN = os.environ.get("YIVI_SERVER_TOKEN")

# Celery
CELERY_BROKER_URL = os.environ.get("CELERY_BROKER_URL", "redis://localhost:6379/0")
CELERY_RESULT_BACKEND = os.environ.get("CELERY_RESULT_BACKEND", "redis://localhost:6379/0")
# Keep retrying the broker connection if redis isn't up yet when the worker
# starts (e.g. during a deploy); also silences the celery 6.0 deprecation
# warning about this default changing.
CELERY_BROKER_CONNECTION_RETRY_ON_STARTUP = True
