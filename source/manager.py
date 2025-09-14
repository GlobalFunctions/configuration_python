class ConfigurationManager:
    def __init__(self):
        self.config = {}

    def load(self, file, loader):
        with open(location, 'r') as file:
            tokens = loader(file)
        self.config.update(tokens)

    def get(self, key):
        keys = key.split('.')
        care = self.config
        for a in keys:
            care = care[a]
            if care is None:
                raise ValueException()
        return care
