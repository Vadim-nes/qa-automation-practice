import os
from dataclasses import dataclass, field
from dotenv import load_dotenv


class ConfigException(Exception):
    pass

def get_config_param(config_param: str):
    param = os.getenv(config_param)
    if not param:
        raise ConfigException(f"Переменная окружения {config_param} не задана")
    return param

load_dotenv()

@dataclass(frozen = True)
class Config:
    base_url: str
    username: str
    password: str = field(repr = False)

    @classmethod
    def get_config(cls):
        load_dotenv()
        return cls(
            base_url = get_config_param("SF_BASE_URL"),
            username = get_config_param("SF_USERNAME"),
            password = get_config_param("SF_PASSWORD")
        )


if __name__ == "__main__":
    print(Config.get_config())
