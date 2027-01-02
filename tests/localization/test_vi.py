from __future__ import annotations

import pendulum


def test_date_formats():
    dt = pendulum.datetime(2026, 9, 2, 15, 4, 5)
    assert dt.format("L", locale="vi") == "02/09/2026"
    assert dt.format("LL", locale="vi") == "2 tháng 9 năm 2026"
    assert dt.format("LLL", locale="vi") == "15:04 2 tháng 9 năm 2026"
    assert dt.format("LLLL", locale="vi") == "15:04 Thứ Tư, 2 tháng 9 năm 2026"
    assert dt.format("LT", locale="vi") == "15:04"
    assert dt.format("LTS", locale="vi") == "15:04:05"


def test_parse_months_and_day_periods():
    fmt = "D MMMM YYYY h:mm A"
    for hour, period in [(0, "SA"), (12, "CH")]:
        dt = pendulum.datetime(2026, 12, 6, hour, 30)
        text = dt.format(fmt, locale="vi")
        assert text == f"6 tháng 12 2026 12:30 {period}"
        assert pendulum.from_format(text, fmt, locale="vi") == dt


def test_diff_for_humans():
    now = pendulum.datetime(2026, 9, 2)
    with pendulum.travel_to(now, freeze=True):
        assert now.subtract(seconds=1).diff_for_humans(locale="vi") == "vài giây trước"
        assert now.add(seconds=2).diff_for_humans(locale="vi") == "vài giây nữa"
        assert now.subtract(days=3).diff_for_humans(locale="vi") == "3 ngày trước"
        assert now.add(hours=2).diff_for_humans(locale="vi") == "sau 2 giờ nữa"

    later = now.add(minutes=15)
    assert later.diff_for_humans(now, locale="vi") == "15 phút sau"
    assert now.diff_for_humans(later, locale="vi") == "15 phút trước"
    assert later.diff_for_humans(now, absolute=True, locale="vi") == "15 phút"
