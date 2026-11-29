import pytest
from qa_tools.config import Config, ConfigException


def test_config_missing_variable(monkeypatch):
    monkeypatch.setenv("SF_BASE_URL", "https://123.com")
    monkeypatch.setenv("SF_USERNAME", "user")
    monkeypatch.delenv("SF_PASSWORD", raising= False)

    with pytest.raises(ConfigException, match="SF_PASSWORD"):
        Config.get_config()



