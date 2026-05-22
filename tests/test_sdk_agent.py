import pytest

from src.sdk.agent import BaseAgent


class DummyAgent(BaseAgent):
    async def setup(self) -> None:
        pass

    async def handle_task(self, task):
        return task

    async def cleanup(self) -> None:
        pass


class TestBaseAgentMetadata:
    def setup_method(self):
        self.agent = DummyAgent("agent-1", "Dummy")

    def test_set_metadata_accepts_non_empty_string_key(self):
        self.agent.set_metadata("trace_id", "abc123")

        assert self.agent.get_metadata("trace_id") == "abc123"

    @pytest.mark.parametrize("key", ["", "   "])
    def test_set_metadata_rejects_empty_string_keys(self, key):
        with pytest.raises(ValueError, match="non-empty string"):
            self.agent.set_metadata(key, "value")

    def test_set_metadata_rejects_non_string_keys(self):
        with pytest.raises(TypeError, match="must be a string"):
            self.agent.set_metadata(123, "value")
