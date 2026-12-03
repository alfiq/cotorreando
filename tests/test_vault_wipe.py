"""Zeroing decrypted buffers: wipe() itself, and that data still reads back after the buffers change."""

import sys

import numpy as np
import pytest

from cotorreando import vault as v
from cotorreando.lora import env

# -- wipe ----------------------------------------------------------------------


def test_wipe_zeroes_arrays_and_bytearrays():
    audio = np.arange(1, 9, dtype=np.float32)
    raw = bytearray(b"secreto")
    v.wipe(audio, raw)
    assert not audio.any()
    assert raw == bytearray(len(b"secreto"))


def test_wipe_ignores_none_and_empty_buffers():
    v.wipe(None, np.zeros(0, np.float32), bytearray(), None)


def test_wipe_handles_several_arrays_at_once():
    a, b = np.ones(4, np.float32), np.full(3, 7, np.float32)
    v.wipe(a, b)
    assert not a.any() and not b.any()


def test_wipe_rejects_immutable_bytes():
    # bytes cannot be changed, so pretending to wipe them would leave the data in memory.
    with pytest.raises(TypeError):
        v.wipe(b"datos")


# -- data still reads back correctly -------------------------------------------


def test_record_reads_back_and_is_owned_memory(unlocked_vault, fake_audio):
    rid = unlocked_vault.add_record({"kind": "dictation", "text": "hola"}, fake_audio)
    meta, audio = unlocked_vault.read_record(rid)
    assert meta["text"] == "hola" and meta["id"] == rid
    assert audio.dtype == np.float32 and audio.flags.writeable and audio.flags.owndata
    np.testing.assert_allclose(audio, fake_audio, atol=1e-4)  # 16-bit quantization, scaled by 32767 and 32768


def test_wiping_a_read_record_does_not_touch_the_stored_one(unlocked_vault, fake_audio):
    rid = unlocked_vault.add_record({"kind": "dictation", "text": "x"}, fake_audio)
    _, first = unlocked_vault.read_record(rid)
    v.wipe(first)
    assert not first.any()
    _, again = unlocked_vault.read_record(rid)
    assert np.abs(again).max() > 0.4


def test_reading_roundtrip_after_wipe(unlocked_vault, fake_audio):
    unlocked_vault.save_reading("es", 0, fake_audio)
    audio = unlocked_vault.read_reading("es", 0)
    v.wipe(audio)
    assert unlocked_vault.read_reading("es", 0).shape == fake_audio.shape


def test_private_json_and_journal_still_decode(unlocked_vault):
    unlocked_vault.save_private("words", {"ñandú": [1, 2, 3]})
    assert unlocked_vault.load_private("words", None) == {"ñandú": [1, 2, 3]}
    assert unlocked_vault.load_private("missing", "por defecto") == "por defecto"
    unlocked_vault.add_event({"kind": "correction", "old": "a", "new": "b"})
    events = unlocked_vault.read_events()
    assert events == [{"kind": "correction", "old": "a", "new": "b"}]


def test_private_locked_still_raises(unlocked_vault):
    unlocked_vault.save_private("words", [1])
    unlocked_vault.lock()
    with pytest.raises(v.Locked):
        unlocked_vault.load_private("words", None)


# -- the feeder must finish before the payload is wiped -------------------------


def test_stream_accepts_bytearray_payload_and_waits_for_it():
    payload = bytearray(b"x" * 300_000)
    seen = []
    code = "import sys; print(len(sys.stdin.buffer.read(300000)))"  # stdin stays open, so read exactly
    env._stream([sys.executable, "-c", code], seen.append, payload)
    assert seen == ["300000"]
