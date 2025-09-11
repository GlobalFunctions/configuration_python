import yaml
import json

def local_yaml(location):
    ## Add check to promote safety (local files, has permission, correct file type)
    with open(location, 'r') as file:
        return yaml.safe_load(file)

def local_json(location):
    with open(location, 'r') as file:
        return json.safe_load(file)
