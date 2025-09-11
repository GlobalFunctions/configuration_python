from .parsers import local_yaml

class ConfigurationManager:
    def __init__(self):
        self.config = {}

    def load(self, file):
        self.config.update(local_yaml(file))
    
    def get(self, key):
        keys = key.split('.')
        care = self.config
        for a in keys:
            care = care[a]
            if care is None:
                raise ValueException()
        return care
