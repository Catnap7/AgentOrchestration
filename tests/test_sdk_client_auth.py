import pytest

from src.sdk.client import OrchestratorClient


class TestOrchestratorClientAuth:
    def test_request_rejects_missing_api_key_before_http(self, monkeypatch):
        monkeypatch.delenv("AO_API_KEY", raising=False)
        client = OrchestratorClient(base_url="http://example.test")

        with pytest.raises(ValueError, match="api_key must be configured"):
            client.list_agents()

    def test_request_rejects_blank_api_key_before_http(self):
        client = OrchestratorClient(base_url="http://example.test", api_key="   ")

        with pytest.raises(ValueError, match="api_key must be configured"):
            client.list_agents()
