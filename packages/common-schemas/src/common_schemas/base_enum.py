from __future__ import annotations

from enum import StrEnum, unique
from typing import Mapping, Self


@unique  # Ensures no duplicate names or values
class BaseEnum(StrEnum):
  """
  Common base for string enums with enhanced functionality and developer-friendly helpers.

  This base class provides a standardized foundation for all string enums in the project,
  offering automatic value generation, flexible lookups, and convenient utility methods.

  Key Features
  -----------
  • **Automatic Values**: Uses lowercase names as values by default (`RED` → `"red"`)
  • **Flexible Lookups**: Case-insensitive and slug-friendly lookups
  • **String Integration**: Inherits all string methods while maintaining enum semantics
  • **Developer Tools**: Convenient methods for serialization and introspection

  Examples
  --------
  Basic usage:
      >>> class Color(BaseEnum):
      ...   RED = auto()
      ...   BLUE = auto()
      ...   GREEN = auto()
      >>> Color.RED
      Color.RED
      >>> Color.RED.value
      'red'
      >>> str(Color.RED)
      'Red'

  Flexible lookups:
      >>> Color("red")  # By value
      Color.RED
      >>> Color("RED")  # Case insensitive
      Color.RED
      >>> Color("red-blue")  # Slug format
      Color.RED_BLUE

  Utility methods:
      >>> Color.values()
      ['red', 'blue', 'green']
      >>> Color.names()
      ['RED', 'BLUE', 'GREEN']
      >>> Color.as_dict()
      {'RED': 'red', 'BLUE': 'blue', 'GREEN': 'green'}
  """

  def _generate_next_value_(
    name: str,
    start: int,
    count: int,
    last_values: list[str],
  ) -> str:
    """
    Generate automatic values for enum members.

    This method is called by Python's enum system when `auto()` is used.
    It converts the member name to lowercase to create the value.

    Parameters
    ----------
    name : str
        The name of the enum member (e.g., "RED", "BLUE")
    start : int
        Starting value (unused in this implementation)
    count : int
        Number of members processed so far (unused)
    last_values : list[str]
        List of previously generated values (unused)

    Returns
    -------
    str
        The lowercase version of the member name

    Examples
    --------
    >>> class Status(BaseEnum):
    ...   ACTIVE = auto()  # value becomes "active"
    ...   INACTIVE = auto()  # value becomes "inactive"
    ...   PENDING = auto()  # value becomes "pending"
    >>> Status.ACTIVE.value
    'active'
    >>> Status.INACTIVE.value
    'inactive'
    """
    return name.lower()

  def __str__(self) -> str:
    """
    Return a human-friendly string representation.

    Returns the value in title case (first letter capitalized),
    making it perfect for display in user interfaces and logs.

    Returns
    -------
    str
        Title-cased value of the enum member

    Examples
    --------
    >>> class Priority(BaseEnum):
    ...   HIGH = auto()
    ...   MEDIUM = auto()
    ...   LOW = auto()
    >>> str(Priority.HIGH)
    'High'
    >>> str(Priority.MEDIUM)
    'Medium'
    >>> print(f"Priority: {Priority.LOW}")
    Priority: Low
    """
    return self.value.capitalize()

  def __repr__(self) -> str:
    """
    Return a developer-friendly string representation.

    Shows the class name and member name, perfect for debugging
    and development tools.

    Returns
    -------
    str
        Class name and member name in format "ClassName.MEMBER_NAME"

    Examples
    --------
    >>> class UserRole(BaseEnum):
    ...   ADMIN = auto()
    ...   USER = auto()
    >>> repr(UserRole.ADMIN)
    'UserRole.ADMIN'
    >>> UserRole.ADMIN  # In interactive console
    UserRole.ADMIN
    """
    return f"{self.__class__.__name__}.{self.name}"

  @classmethod
  def values(cls) -> list[str]:
    """
    Get all enum values in definition order.

    Useful for:
    - API documentation generation
    - Form dropdown options
    - Database migration scripts
    - Validation against allowed values

    Returns
    -------
    list[str]
        List of all enum values in the order they were defined

    Examples
    --------
    >>> class PaymentStatus(BaseEnum):
    ...   PENDING = auto()
    ...   PROCESSING = auto()
    ...   COMPLETED = auto()
    ...   FAILED = auto()
    >>> PaymentStatus.values()
    ['pending', 'processing', 'completed', 'failed']
    """
    return [m.value for m in cls]

  @classmethod
  def names(cls) -> list[str]:
    """
    Get all enum member names in definition order.

    Useful for:
    - Code generation
    - Reflection and introspection
    - Debugging and logging
    - Dynamic enum manipulation

    Returns
    -------
    list[str]
        List of all enum member names in the order they were defined

    Examples
    --------
    >>> class CardType(BaseEnum):
    ...   VISA = auto()
    ...   MASTERCARD = auto()
    ...   AMEX = auto()
    >>> CardType.names()
    ['VISA', 'MASTERCARD', 'AMEX']
    """
    return [m.name for m in cls]

  @classmethod
  def as_dict(cls) -> Mapping[str, str]:
    """
    Get enum as a name-to-value mapping.

    Perfect for:
    - OpenAPI/Swagger documentation
    - Configuration files
    - Database lookups
    - Serialization to JSON

    Returns
    -------
    Mapping[str, str]
        Dictionary mapping member names to their values

    Examples
    --------
    >>> class Environment(BaseEnum):
    ...   DEVELOPMENT = auto()
    ...   STAGING = auto()
    ...   PRODUCTION = auto()
    >>> Environment.as_dict()
    {'DEVELOPMENT': 'development', 'STAGING': 'staging', 'PRODUCTION': 'production'}

    >>> # Use in API documentation
    >>> api_docs = {
    ...   "environment": {
    ...     "type": "string",
    ...     "enum": list(Environment.as_dict().values()),
    ...     "description": "Deployment environment",
    ...   }
    ... }
    """
    return {m.name: m.value for m in cls}

  @classmethod
  def _missing_(cls, value: object) -> Self | None:
    """
    Provide flexible, case-insensitive lookup for enum members.

    This method enables lookups that are:
    - Case-insensitive: "red", "RED", "Red" all work
    - Slug-friendly: "red-blue" matches "RED_BLUE"
    - Name or value based: Can use either member names or values

    Parameters
    ----------
    value : object
        The value to look up (typically a string)

    Returns
    -------
    Self | None
        The matching enum member, or None if no match found

    Examples
    --------
    >>> class UserStatus(BaseEnum):
    ...   ACTIVE = auto()
    ...   INACTIVE = auto()
    ...   SUSPENDED = auto()
    >>> # Case insensitive lookups
    >>> UserStatus("active")
    UserStatus.ACTIVE
    >>> UserStatus("ACTIVE")
    UserStatus.ACTIVE
    >>> UserStatus("Active")
    UserStatus.ACTIVE
    ...
    >>> # Slug format lookups
    >>> UserStatus("user-active")  # Matches USER_ACTIVE
    UserStatus.USER_ACTIVE
    >>> UserStatus("user_suspended")  # Matches USER_SUSPENDED
    UserStatus.USER_SUSPENDED
    """
    if not isinstance(value, str):
      return None

    # Normalize the input: replace dashes with underscores and convert to lowercase
    normalized = value.replace("-", "_").lower()

    # Try to match against member names or values
    for member in cls:
      if member.name.lower() == normalized or member.value.lower() == normalized:
        return member
    return None
