from datetime import datetime


def convert_to_unix(value: datetime | str | float | None) -> int | None:
  if value is None:
    return None

  if isinstance(value, float | int):
    # Validate if the float is a plausible Unix timestamp
    try:
      datetime.fromtimestamp(int(value))
    except (OverflowError, OSError, ValueError):
      raise ValueError(f"Floatvalue {value} is not a valid Unix timestamp.")
    return int(value)

  if isinstance(value, str):
    # Check if the string is a numeric value
    if value.isdigit():
      # Convert numeric string to an integer
      numeric_value = int(value)
      try:
        datetime.fromtimestamp(int(numeric_value))
      except (OverflowError, OSError, ValueError):
        raise ValueError(f"Numeric string value '{value}' is not a valid Unix timestamp.")
      return numeric_value

    # Attempt to parse the string into a datetime object
    try:
      dt = datetime.fromisoformat(value)
    except ValueError:
      raise ValueError(f"String value '{value}' is not a valid ISO 8601 datetime.")
    return int(dt.timestamp())

  if isinstance(value, datetime):
    return int(value.timestamp())
