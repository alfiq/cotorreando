"""The blob's hover tip rotates through its phrases and ends with the hotkey."""

import pytest

pytest.importorskip("PySide6")

from PySide6.QtCore import QEvent, QPointF
from PySide6.QtGui import QEnterEvent
from PySide6.QtTest import QTest

from cotorreando.blob import TIP_DELAY_MS, TIP_S, Blob
from cotorreando.i18n import set_language, tr


@pytest.fixture(autouse=True)
def spanish(qapp):
    set_language("es")
    yield
    set_language("es")


def test_tips_rotate_and_show_the_hotkey():
    blob = Blob()
    blob.set_hotkey("ctrl+win")
    tips = [blob.next_tip() for _ in range(4)]
    assert tips[0] == f"{tr('blob_tip0')} (Ctrl+Win)"
    assert len(set(tips[:3])) == 3
    assert tips[3] == tips[0]


def test_tip_without_hotkey_is_just_the_phrase():
    blob = Blob()
    assert blob.next_tip() == tr("blob_tip0")


def test_bubble_appears_after_the_wait_and_hides_after_its_time():
    blob = Blob()
    blob.enterEvent(QEnterEvent(QPointF(), QPointF(), QPointF()))
    assert not blob._bubble.isVisible()
    QTest.qWait(TIP_DELAY_MS + 200)
    assert blob._bubble.isVisible()
    assert blob._bubble.text == tr("blob_tip0")
    QTest.qWait(int(TIP_S * 1000) + 300)
    assert not blob._bubble.isVisible()


def test_leaving_before_the_wait_cancels_the_bubble():
    blob = Blob()
    blob.enterEvent(QEnterEvent(QPointF(), QPointF(), QPointF()))
    blob.leaveEvent(QEvent(QEvent.Type.Leave))
    QTest.qWait(TIP_DELAY_MS + 200)
    assert not blob._bubble.isVisible()
