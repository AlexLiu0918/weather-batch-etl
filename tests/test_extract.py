import pytest

from pipeline.extract import parse_country_metadata


def test_parse_nested_name_uses_common_name():
    payload = {
        "name": {"common": "France", "official": "French Republic"},
        "population": 67391582,
    }
    result = parse_country_metadata(payload, "FR")
    assert result == {
        "country_code": "FR",
        "country_name": "France",
        "country_population": 67391582,
    }


def test_parse_flat_name_string():
    payload = {"name": "Germany", "population": 83240525}
    result = parse_country_metadata(payload, "DE")
    assert result["country_name"] == "Germany"
    assert result["country_population"] == 83240525


def test_parse_list_payload():
    payload = [{"name": {"common": "Spain"}, "population": 47}]
    result = parse_country_metadata(payload, "ES")
    assert result["country_name"] == "Spain"
    assert result["country_code"] == "ES"


def test_parse_rejects_deprecation_error():
    payload = {
        "success": False,
        "data": None,
        "errors": [{"message": "This API version has been deprecated."}],
    }
    with pytest.raises(ValueError, match="GB"):
        parse_country_metadata(payload, "GB")
