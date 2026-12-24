# pypurs: raw
import asyncio
import sys

_PENDING_TASKS = sys.modules.setdefault("_pypurs_pending_tasks", set())


def setTimeout(ms):
    def _g(eff):
        def _eff():
            loop = asyncio.get_running_loop()

            async def _task():
                await asyncio.sleep(max(0.0, ms / 1000.0))
                eff()

            t = loop.create_task(_task())
            _PENDING_TASKS.add(t)
            t.add_done_callback(lambda done: _PENDING_TASKS.discard(done))

        return _eff

    return _g
