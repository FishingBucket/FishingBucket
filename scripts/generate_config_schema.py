import json
from src.backend.config import Config

with open("../config.schema.json", "w+") as f:
    f.write(json.dumps(Config.model_json_schema(), indent=2))