from parser import parse_config_line


def test_parses_simple_value():
    assert parse_config_line("model=gpt-5") == ("model", "gpt-5")


def test_parses_value_containing_equals_sign():
    assert parse_config_line(
        "url=https://example.com/search?q=python"
    ) == (
        "url",
        "https://example.com/search?q=python",
    )