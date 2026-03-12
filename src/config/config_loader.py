import yaml
from pathlib import Path


class ConfigLoader:
    @staticmethod
    def load(path):
        config_path = Path(path)

        if not config_path.exists():
            raise FileNotFoundError(f"Config file not found: {config_path}")

        with open(config_path, "r") as f:
            config = yaml.safe_load(f)

        return config
