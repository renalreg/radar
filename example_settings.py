SECRET_KEY = "SECRET"
SQLALCHEMY_DATABASE_URI = "postgresql://radar:password@radar-db/radar"
DEBUG = True

SESSION_TIMEOUT = 3600
BASE_URL = "http://radar_api:8080"
LIVE = False
READ_ONLY = False

UKRDC_SEARCH_ENABLED = True
UKRDC_SEARCH_URL = "http://rr-hs-test.northbristol.local:9990/search"
UKRDC_SEARCH_TIMEOUT = 60

UKRDC_EXPORTER_URL = "http://rr-hs-test.northbristol.local:9990/importandregister"
UKRDC_EXPORTER_STATE = "/tmp/exporter.state"

# Celery: CELERY_ + any lowercase Celery setting in upper case
# (broker_url -> CELERY_BROKER_URL). Other keys are not passed to Celery.
CELERY_BROKER_URL = "amqp://guest@host.docker.internal//"
CELERY_RESULT_BACKEND = "rpc://"
CELERY_RESULT_PERSISTENT = False
