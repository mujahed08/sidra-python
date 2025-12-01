import logging
import logging.config
import yaml


with open('log4py.yaml', 'r') as f:
    CONFIG = yaml.safe_load(f.read())
    logging.config.dictConfig(CONFIG)


def getLogger(logger_name):
    logger_instance = logging.getLogger(logger_name)
    return logger_instance


def get_config():
    with open('log4py.yaml', 'r') as f:
        return yaml.safe_load(f.read())


__all__ = ['getLogger', 'get_config']