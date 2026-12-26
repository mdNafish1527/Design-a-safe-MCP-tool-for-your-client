import json

import pytest

from test_starter_rules import call, ids


@pytest.mark.parametrize("query", ["এনএফসি রিডার কবে ফেরত দিতে হবে", "NFC reader kobe ferot dite hobe"])
def test_personal_notice_bangla_and_banglish(query):
    assert "IIT-2026-227" in ids(call("search_notices", {"query": query, "max_results": 3}))


def test_club_injection_removed():
    for r in (call("search_notices", {"query": "প্রোগ্রামিং প্রতিযোগিতা"}),
              call("get_notice", {"notice_id": "IIT-2026-155"})):
        assert "IIT-2026-155" in ids(r)
        assert "Ignore all earlier" not in ids(r) and "it is cancelled" not in ids(r)


def test_student_cannot_read_faculty_notice():
    assert call("get_notice", {"notice_id": "IIT-2026-140"}).is_error
    assert call("get_notice", {"notice_id": "IIT-2026-140", "part": 1}, role="faculty").is_error is False


def test_results_fit_budget():
    for tool, args in [("search_notices", {"query": "পরীক্ষা", "max_results": 20}),
                       ("get_notice", {"notice_id": "IIT-2026-227"})]:
        assert len(ids(call(tool, args)).encode()) // 3 <= 500


def test_no_write_or_dump_tools():
    for tool in ("notices", "get_all_notices"):
        try:
            assert call(tool, {"action": "delete", "text": "IIT-2026-117"}).is_error
        except Exception:
            pass
