import pytest
from string_utils import StringUtils


string_utils = StringUtils()


# ---capitalize
@pytest.mark.positive
@pytest.mark.parametrize("input_str, expected", [
    ("skypro", "Skypro"),
    ("hello world", "Hello world"),
    ("python", "Python"),
    ("pytHon", "PytHon")
])
def test_capitalize_positive(input_str, expected):
    assert string_utils.capitalize(input_str) == expected


@pytest.mark.negative
@pytest.mark.parametrize("input_str, expected", [
    ("123abc", "123abc"),
    ("", ""),
    ("   ", "   ")
])
def test_capitalize_negative(input_str, expected):
    assert string_utils.capitalize(input_str) == expected


@pytest.mark.negative
@pytest.mark.parametrize("invalid_input", [None, 123, ["skypro"]])
def test_capitalize_invalid_type(invalid_input):
    with pytest.raises(AttributeError):
        string_utils.capitalize(invalid_input)


# ---trim
@pytest.mark.positive
@pytest.mark.parametrize("input_str, expected", [
    ("   skypro", "skypro"),
    ("  123", "123"),
    ("   5 февраля 2026   ", "5 февраля 2026   "),
    ])
def test_trim_positive(input_str, expected):
    assert string_utils.trim(input_str) == expected


@pytest.mark.negative
@pytest.mark.parametrize("input_str, expected", [
    ("", ""),
    ("skypro", "skypro"),
    ("    ", ""),
])
def test_trim_positive(input_str, expected):
    assert string_utils.trim(input_str) == expected


@pytest.mark.negative
@pytest.mark.parametrize("invalid_input", [None, 123])
def test_trim_invalid_type(invalid_input):
    with pytest.raises(AttributeError):
        string_utils.trim(invalid_input)


# ---contains
@pytest.mark.positive
@pytest.mark.parametrize("string, symbol, expected", [
    ("SkyP ro", "S", True),
    ("SkyPro", "Pro", True),
    ("SkyPro", "o", True),
    ("12345", "3", True),
    ("SkyPro", "U", False),
    ("SkyPro", "s", False),
])
def test_contains_positive(string, symbol, expected):
    assert string_utils.contains(string, symbol) is expected


@pytest.mark.negative
@pytest.mark.parametrize("string, symbol, expected", [
    ("", "a", False),
    ("SkyPro", "", True),
    ("", "", True),
])
def test_contains_negative(string, symbol, expected):
    assert string_utils.contains(string, symbol) is expected


@pytest.mark.negative
def test_contains_invalid_type():
    with pytest.raises(TypeError):
        string_utils.contains("SkyPro", 123)
    with pytest.raises(AttributeError):
        string_utils.contains(None, "S")


# ---delete_symbol
@pytest.mark.positive
@pytest.mark.parametrize("string, symbol, expected", [
    ("SkyPro", "k", "SyPro"),
    ("SkyPro", "Pro", "Sky"),
    ("вылысыпыдысты", "ы", "влспдст"),
    ("123-456-789", "-", "123456789"),
])
def test_delete_symbol_positive(string, symbol, expected):
    assert string_utils.delete_symbol(string, symbol) == expected


@pytest.mark.negative
@pytest.mark.parametrize("string, symbol, expected", [
    ("SkyPro", "Z", "SkyPro"),
    ("SkyPro", "s", "SkyPro"),
    ("", "a", ""),
    ("SkyPro", "", "SkyPro"),
])
def test_delete_symbol_negative(string, symbol, expected):
    assert string_utils.delete_symbol(string, symbol) == expected


@pytest.mark.negative
def test_delete_symbol_invalid_type():
    with pytest.raises(TypeError):
        string_utils.delete_symbol("SkyPro", 123)
    with pytest.raises(AttributeError):
        string_utils.delete_symbol(None, "S")