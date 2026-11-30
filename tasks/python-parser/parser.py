def parse_config_line(line: str) -> tuple[str, str]:
    """Parse a configuration line written as key=value."""
    key, value = line.strip().split("=", 1)
    return key.strip(), value.strip()