import asyncio

import pytest

from src.sdk.decorators import task


class TestTaskDecorator:
    def test_task_decorator_accepts_async_function(self):
        @task(name="sample")
        async def sample_handler():
            return "done"

        assert sample_handler.__task_config__["name"] == "sample"
        assert asyncio.run(sample_handler()) == "done"

    def test_task_decorator_rejects_sync_function(self):
        def sync_handler():
            return "done"

        with pytest.raises(TypeError, match="must be async functions"):
            task()(sync_handler)
