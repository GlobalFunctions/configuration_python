from .parsers import local_yaml

class ConfigurationManager:
    def __init__(self):
        self.config = {}

    def load(self, file):
        self.config.update(local_yaml(file))
