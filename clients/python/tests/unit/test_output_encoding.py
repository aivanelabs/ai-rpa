import io
import sys

from agent_android import cli


def test_main_switches_a_legacy_code_page_stream_to_utf8(monkeypatch):
    raw = io.BytesIO()
    stream = io.TextIOWrapper(raw, encoding="cp1252")
    monkeypatch.setattr(sys, "stdout", stream)
    monkeypatch.setattr(sys, "stderr", io.TextIOWrapper(io.BytesIO(), encoding="cp1252"))

    cli._use_utf8_output()
    print("\u256d\u2500\u256e")
    stream.flush()

    assert raw.getvalue().decode("utf-8").strip() == "\u256d\u2500\u256e"
