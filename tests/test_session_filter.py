import ctypes
from ctypes import wintypes
from types import SimpleNamespace

import pytest

from cotorreando import app

PBT_APMRESUMEAUTOMATIC = 0x0012


class Recorder:
    """Stands in for the three callbacks and remembers which ones ran."""

    def __init__(self, query_answer=False):
        self.query_answer = query_answer
        self.calls = []

    def on_query_end(self):
        self.calls.append("query")
        return self.query_answer

    def on_suspend(self):
        self.calls.append("suspend")

    def on_end(self):
        self.calls.append("end")


def fake_msg(message, wparam=0, lparam=0):
    """A MSG as Windows hands it to a native event filter. Keep the result alive while it is used."""
    return wintypes.MSG(0, message, wparam, lparam)


def dispatch(recorder, msg):
    event_filter = app.SessionFilter(recorder.on_query_end, recorder.on_suspend, recorder.on_end)
    return event_filter.nativeEventFilter(b"windows_generic_MSG", ctypes.addressof(msg))


def test_suspend_locks_through_on_suspend_only():
    recorder = Recorder()
    msg = fake_msg(app.WM_POWERBROADCAST, app.PBT_APMSUSPEND)
    assert dispatch(recorder, msg) == (False, 0)
    assert recorder.calls == ["suspend"]


def test_lock_is_skipped_while_training_runs():
    """_lock_vault must leave the vault open during training; _training_over locks it later."""

    class Vault:
        locks = 0

        def lock(self):
            self.locks += 1

    class Learner:
        vault = Vault()

    fake = SimpleNamespace(learner=Learner(), screen=object())  # a TrainingScreen is running
    app.Cotorreando._lock_vault(fake)
    assert Learner.vault.locks == 0

    fake.screen = None
    app.Cotorreando._lock_vault(fake)
    assert Learner.vault.locks == 1


def test_resume_and_other_power_events_do_nothing():
    recorder = Recorder()
    assert dispatch(recorder, fake_msg(app.WM_POWERBROADCAST, PBT_APMRESUMEAUTOMATIC)) == (False, 0)
    assert recorder.calls == []


@pytest.mark.parametrize(("wparam", "expected"), [(1, ["end"]), (0, [])])
def test_end_session_locks_only_when_session_really_ends(wparam, expected):
    recorder = Recorder()
    assert dispatch(recorder, fake_msg(app.WM_ENDSESSION, wparam)) == (False, 0)
    assert recorder.calls == expected


def test_query_end_session_held_back_as_before():
    recorder = Recorder(query_answer=True)
    msg = fake_msg(app.WM_QUERYENDSESSION, 0, 0)
    assert dispatch(recorder, msg) == (True, 0)
    assert recorder.calls == ["query"]


def test_query_end_session_passes_through_as_before():
    recorder = Recorder(query_answer=False)
    assert dispatch(recorder, fake_msg(app.WM_QUERYENDSESSION, 0, 0)) == (False, 0)
    assert recorder.calls == ["query"]


def test_critical_query_end_session_is_not_asked():
    recorder = Recorder(query_answer=True)
    msg = fake_msg(app.WM_QUERYENDSESSION, 0, app.ENDSESSION_CRITICAL)
    assert dispatch(recorder, msg) == (False, 0)
    assert recorder.calls == []
