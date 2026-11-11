import pytest
import requests
from unittest.mock import patch, Mock
from currency_converter import (
    get_rates,
    convert,
    NetworkFailureError,
    BadStatusError,
    UnknownCurrencyCodeError,
    InvalidAmountError,
    UnexpectedReplyError
)

RATES = {"EUR": 1.0, "USD": 2.0, "NGN": 1000.0}

def test_usd_to_ngn():
    assert convert(10, "USD", "NGN", RATES) == pytest.approx(5000)

def test_same_currency():
    assert convert(10, "usd", "USD", RATES) == pytest.approx(10)

def test_unknown_from_code():
    with pytest.raises(UnknownCurrencyCodeError):
         convert(10, "AAA", "NGN", RATES)

def test_unknown_to_code():
    with pytest.raises(UnknownCurrencyCodeError):
         convert(10, "EUR", "AAA", RATES)

@pytest.mark.parametrize("code" , [" EUR ", "  eur "])
def test_whitespace_in_from_code_and_to_code(code):
    assert convert(10, code, "EUR", RATES) == pytest.approx(10)
    assert convert(10, "EUR", code, RATES) == pytest.approx(10)

def test_non_json_reply():
    fake = Mock()
    fake.json.side_effect = requests.exceptions.JSONDecodeError("bad", "", 0)
    with patch("currency_converter.requests.get", return_value=fake):
         with pytest.raises(UnexpectedReplyError):
              get_rates()

@pytest.mark.parametrize("bad", [-5,0,"5",True,float("nan")])
def test_invalid_amount_raises_invalid_amount_error(bad):
    with pytest.raises(InvalidAmountError):
         convert(bad, "usd", "ngn", RATES)

def test_that_get_rates_returns_500():
    fake = Mock()
    fake.raise_for_status.side_effect = requests.exceptions.HTTPError(response=Mock(status_code=500))

    with patch("currency_converter.requests.get", return_value=fake):
        with pytest.raises(BadStatusError):
             get_rates()

def test_connection_failure_raises_network_failure_error():
    with patch("currency_converter.requests.get", side_effect=requests.exceptions.ConnectionError):
         with pytest.raises(NetworkFailureError):
              get_rates()

def test_reply_missing_quote():
    fake = Mock()
    fake.json.return_value = [{'date': '2026-11-08', 'base': 'EUR', 'rate': 0.0088363}, {'date': '2026-11-08', 'base': 'EUR', 'rate': 6.3623}]

    with patch("currency_converter.requests.get", return_value=fake):
        with pytest.raises(UnexpectedReplyError):
             get_rates()

def test_get_rates_returns_code_to_rate_dict():
    fake = Mock()
    fake.raise_for_status.return_value = None
    fake.json.return_value = [
        {"date": "2026-11-08", "base": "EUR", "quote": "EUR", "rate": 1.0},
        {"date": "2026-11-08", "base": "EUR", "quote": "USD", "rate": 2.0},
        {"date": "2026-11-08", "base": "EUR", "quote": "NGN", "rate": 1000.0},
    ]

    with patch("currency_converter.requests.get", return_value=fake):
         result = get_rates()

    assert result == {"EUR" : 1.0, "USD": 2.0, "NGN": 1000.0}

def test_timeout():
    fake_response = Mock()
    fake_response.json.return_value = [
        {"quote": "EUR", "rate": 1.0},
    ]

    with patch("currency_converter.requests.get", return_value=fake_response) as mock_get:
         get_rates()
    assert mock_get.call_args.kwargs["timeout"] == 15