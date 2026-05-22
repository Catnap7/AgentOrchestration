import pytest

from src.sdk.client import OrchestratorClient


class RecordingClient(OrchestratorClient):
    def __init__(self):
        super().__init__(base_url="http://example.test", api_key="test-key")
        self.requests = []

    def _request(self, method, path, data=None):
        self.requests.append((method, path, data))
        return {"ok": True}


class TestOrchestratorClientRegisterAgent:
    def setup_method(self):
        self.client = RecordingClient()

    def test_register_agent_sends_trimmed_name(self):
        result = self.client.register_agent("  worker-one  ", "worker", {"retries": 1})

        assert result == {"ok": True}
        assert self.client.requests == [
            ("POST", "/agents", {
                "name": "worker-one",
                "agent_type": "worker",
                "config": {"retries": 1},
            })
        ]

    @pytest.mark.parametrize("name", ["", "   "])
    def test_register_agent_rejects_blank_names_before_request(self, name):
        with pytest.raises(ValueError, match="non-empty string"):
            self.client.register_agent(name, "worker")

        assert self.client.requests == []
