import pytest

from src.sdk.decorators import on_event


class TestOnEventDecorator:
    def test_on_event_sets_trimmed_event_handler_metadata(self):
        @on_event("  task.completed  ")
        async def handler(event):
            return event

        assert handler.__event_handler__ == "task.completed"

    @pytest.mark.parametrize("event_type", ["", "   "])
    def test_on_event_rejects_blank_event_types(self, event_type):
        with pytest.raises(ValueError, match="non-empty string"):
            on_event(event_type)

    def test_on_event_rejects_non_string_event_types(self):
        with pytest.raises(TypeError, match="must be a string"):
            on_event(None)
