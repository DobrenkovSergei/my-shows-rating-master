import logging
import logging.config

from app.settings import BASE_DIR, env_bound

LOG_FILE_PATH = BASE_DIR / 'logs' / 'app.log'
LOG_FILE_PATH.parent.mkdir(parents=True, exist_ok=True)

LOGGING_CONFIG = {
    'version': 1,
    'disable_existing_loggers': True,
    'formatters': {'standard': {'format': '%(asctime)s [%(levelname)s] %(name)s: %(message)s'}},
    'handlers': {
        'default': {
            'level': 'DEBUG',
            'formatter': 'standard',
            'class': 'logging.StreamHandler',
            'stream': 'ext://sys.stdout',
        },
        'file': {
            'level': 'DEBUG',
            'formatter': 'standard',
            'class': 'logging.FileHandler',
            'filename': str(LOG_FILE_PATH),
            'mode': 'a+',
        },
    },
    'loggers': {
        'app': {'handlers': ['default', 'file'], 'level': env_bound('INFO', 'DEBUG')},
        'uvicorn': {'handlers': ['default', 'file'], 'level': env_bound('INFO', 'DEBUG')},
    },
}

app_logger = logging.getLogger('app')
uvicorn_logger = logging.getLogger('uvicorn')


def bind_loggers():
    logging.config.dictConfig(LOGGING_CONFIG)
