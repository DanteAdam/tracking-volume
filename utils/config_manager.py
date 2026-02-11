import json
import os
from typing import Optional, Dict, Any


class ConfigManager:
    def __init__(self, config_file: str = "config.json"):
        self.config_file = config_file

    def load_config(self) -> Dict[str, Any]:
        if os.path.exists(self.config_file):
            with open(self.config_file, 'r') as f:
                return json.load(f)
        return {}

    def save_config(self, config: Dict[str, Any]) -> None:
        with open(self.config_file, 'w') as f:
            json.dump(config, f, indent=4)

    def get_mt5_path(self) -> Optional[str]:
        config = self.load_config()
        return config.get("mt5_path")

    def set_mt5_path(self, path: str) -> None:
        config = self.load_config()
        config["mt5_path"] = path
        self.save_config(config)