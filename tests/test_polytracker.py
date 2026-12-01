"""Unit tests for deterministic Polymarket Picks helpers.

These tests use local sample data only; they do not call Polymarket or sportsbook APIs.
"""
import pytest

import polytracker as app


def test_num_converts_values_and_uses_default_for_invalid_input():
    assert app.num("12.5") == 12.5
    assert app.num(None, 7) == 7
    assert app.num("not-a-number", 3) == 3


def test_clamp_bounds_values():
    assert app.clamp(-0.2) == 0
    assert app.clamp(0.4) == 0.4
    assert app.clamp(1.8) == 1


def test_rows_of_accepts_api_envelope_and_bare_list():
    rows = [{"id": 1}]
    assert app.rows_of({"data": rows, "pagination": {}}) == rows
    assert app.rows_of(rows) == rows
    assert app.rows_of({"unexpected": rows}) == []


def test_field_prefers_first_nonempty_alias():
    assert app.field({"old": "", "new": 4}, "old", "new") == 4
    assert app.field({}, "missing", default="fallback") == "fallback"


def test_json_list_handles_lists_json_and_invalid_values():
    assert app.json_list([1, 2]) == [1, 2]
    assert app.json_list('[1, "two"]') == [1, "two"]
    assert app.json_list('{"not": "a list"}') == []
    assert app.json_list("broken") == []
    assert app.json_list(None) == []


def test_wallet_flag_detects_two_sided_market_making():
    reason = app.wallet_flag({"two_sided": app.CONFIG["max_two_sided_frac"] + 0.1})
    assert "market maker" in reason
    assert app.wallet_flag({"two_sided": 0.01}) == ""


def test_fee_rate_uses_category_specific_rate_and_default():
    assert app.fee_rate_for("crypto") == 0.07
    assert app.fee_rate_for("geopolitics") == 0.0
    assert app.fee_rate_for("unlisted category") == app.DEFAULT_FEE_RATE


def test_analyze_book_calculates_spread_and_fill_price():
    book = {
        "asks": [{"price": "0.50", "size": "10"}, {"price": "0.55", "size": "10"}],
        "bids": [{"price": "0.47", "size": "20"}],
        "min_order_size": "1",
        "tick_size": "0.01",
    }
    result = app.analyze_book(book, 5)
    assert result["ask"] == pytest.approx(0.50)
    assert result["bid"] == pytest.approx(0.47)
    assert result["spread"] == pytest.approx(0.03)
    assert result["exec_price"] == pytest.approx(0.50)
    assert result["depth"] == pytest.approx(5.0)


def test_independent_count_groups_overlapping_wallets():
    original_min = app.CONFIG["independence_min_positions"]
    original_overlap = app.CONFIG["independence_overlap"]
    try:
        app.CONFIG["independence_min_positions"] = 5
        app.CONFIG["independence_overlap"] = 0.6
        a = {f"market-{i}" for i in range(6)}
        b = {f"market-{i}" for i in range(4)} | {"other-1", "other-2"}
        c = {f"separate-{i}" for i in range(6)}
        assert app.independent_count(["a", "b", "c"], {"a": a, "b": b, "c": c}) == 2
    finally:
        app.CONFIG["independence_min_positions"] = original_min
        app.CONFIG["independence_overlap"] = original_overlap


def test_wilson_returns_full_interval_for_zero_observations():
    assert app.wilson(0, 0) == (0.0, 1.0)


def test_parse_dt_normalizes_z_timestamp_to_utc():
    parsed, date_only = app.parse_dt("2025-01-02T12:30:00Z")
    assert parsed.isoformat() == "2025-01-02T12:30:00+00:00"
    assert date_only is False


def test_parse_market_identifies_total_and_spread():
    assert app.parse_market({"title": "Team A vs. Team B: O/U 220.5", "outcome": "Over"}) == (
        "totals", 220.5, None
    )
    assert app.parse_market({"title": "Spread: Team A (-4.5)"}) == (
        "spreads", -4.5, "Team A"
    )
