from __future__ import annotations

from typing import Any

from pydantic import BaseModel, ConfigDict


class BaseSchema(BaseModel):
  """
  Reusable foundation for response / DTO models across the entire project.

  This base class provides a standardized foundation for all Pydantic models
  in the project, ensuring consistent behavior and convenient utility methods.

  Key Configuration Features:
  * **from_attributes=True** - Enables automatic conversion from ORM objects
    and other objects with attributes. Allows `model_validate(my_orm_obj)`
    to work seamlessly with SQLAlchemy, Django ORM, or any object with attributes.

  * **populate_by_name=True** - Provides flexibility in field naming. If a field
    has an alias (e.g., `user_id: str = Field(alias="userId")`), you can still
    use the original field name when constructing the model.

  * **str_strip_whitespace=True** - Automatically trims leading and trailing
    whitespace on all string fields during validation, preventing common
    data quality issues.

  Sub-classes inherit these sensible defaults and can extend `model_config`
  as needed (e.g., `extra='forbid'` for strict "create" payloads).

  Examples
  --------
  Basic usage:
      >>> class User(BaseSchema):
      ...   id: int
      ...   name: str
      ...   email: str
      >>> user = User(id=1, name="John Doe", email="john@example.com")
      >>> user.to_dict()
      {'id': 1, 'name': 'John Doe', 'email': 'john@example.com'}

  With ORM objects:
      >>> from sqlalchemy import Column, Integer, String
      >>> class UserORM:
      ...   def __init__(self):
      ...     self.id = 1
      ...     self.name = "John Doe"
      ...     self.email = "john@example.com"
      >>> orm_user = UserORM()
      >>> user = User.model_validate(orm_user)  # Works automatically!

  With field aliases:
      >>> class User(BaseSchema):
      ...   user_id: int = Field(alias="userId")
      ...   full_name: str = Field(alias="fullName")
      >>> # Can use either the alias or original name
      >>> user1 = User(userId=1, fullName="John Doe")
      >>> user2 = User(user_id=1, full_name="John Doe")  # Also works!
  """

  model_config = ConfigDict(
    from_attributes=True,
    populate_by_name=True,
    str_strip_whitespace=True,
  )

  def flatten(
    self,
    exclude_none: bool = True,
    exclude_unset: bool = False,
    by_alias: bool = True,
    mode: str = "json",
    exclude: set[str] = set(),
  ) -> dict[str, Any]:
    """
    Flatten a nested dictionary.

    Parameters
    ----------
    exclude : set[str], default=set()
        Fields to exclude from the flattening.
    exclude_none : bool, default=True
        When True, fields with None values are excluded from the output.
    exclude_unset : bool, default=True
        When True, fields that weren't explicitly set are excluded from the output.
    by_alias : bool, default=True
        When True, field aliases are used in the output.
    mode : str, default="json"
        The mode to use for the flattening.
    """

    def flatten_dict_helper(dictionary: dict[str, Any], result: dict[str, Any]) -> None:
      for k, v in dictionary.items():
        if isinstance(v, dict):
          flatten_dict_helper(v, result)
        else:
          result[k] = v

    result: dict[Any, Any] = {}
    flatten_dict_helper(
      self.model_dump(
        exclude_none=exclude_none, exclude_unset=exclude_unset, by_alias=by_alias, mode=mode, exclude=exclude
      ),
      result,
    )

    return result

  def to_dict(self, *, exclude_none: bool = True, **kwargs: Any) -> dict[str, Any]:
    """
    Convert the model to a standard Python dictionary.

    This is the most commonly used serialization method, perfect for:
    - API responses
    - Database operations
    - Logging and debugging
    - Converting to other data formats

    Parameters
    ----------
    exclude_none : bool, default=True
        When True, fields with None values are excluded from the output.
        This creates cleaner, more compact dictionaries.
    **kwargs : Any
        Additional arguments passed to `model_dump()`. Useful options include:
        - `include`: Specify fields to include
        - `exclude`: Specify fields to exclude
        - `by_alias`: Use field aliases in output
        - `exclude_unset`: Exclude fields that weren't explicitly set
        - `exclude_defaults`: Exclude fields with default values

    Returns
    -------
    dict[str, Any]
        Dictionary representation of the model.

    Examples
    --------
    >>> user = User(id=1, name="John", email="john@example.com", age=None)
    >>> user.to_dict()
    {'id': 1, 'name': 'John', 'email': 'john@example.com'}
    >>> user.to_dict(exclude_none=False)
    {'id': 1, 'name': 'John', 'email': 'john@example.com', 'age': None}
    >>> user.to_dict(include={"id", "name"})
    {'id': 1, 'name': 'John'}
    """
    return self.model_dump(exclude_none=exclude_none, **kwargs)

  def to_json(self, *, exclude_none: bool = True, **kwargs: Any) -> str:
    """
    Convert the model to a JSON-encoded string.

    Ideal for:
    - API responses
    - File storage
    - Inter-process communication
    - WebSocket messages

    Parameters
    ----------
    exclude_none : bool, default=True
        When True, fields with None values are excluded from the JSON.
        This creates cleaner, more compact JSON output.
    **kwargs : Any
        Additional arguments passed to `model_dump_json()`. Same options
        as `to_dict()` plus JSON-specific options like `indent`.

    Returns
    -------
    str
        JSON string representation of the model.

    Examples
    --------
    >>> user = User(id=1, name="John", email="john@example.com")
    >>> user.to_json()
    '{"id": 1, "name": "John", "email": "john@example.com"}'
    >>> user.to_json(indent=2)
    '{\n  "id": 1,\n  "name": "John",\n  "email": "john@example.com"\n}'
    """
    return self.model_dump_json(exclude_none=exclude_none, **kwargs)

  def __str__(self) -> str:
    """
    Return a human-friendly string representation.

    Returns the JSON representation (excluding None values) which is
    perfect for logging, debugging, and general display purposes.

    Returns
    -------
    str
        JSON string representation, excluding None values.

    Examples
    --------
    >>> user = User(id=1, name="John", email="john@example.com", age=None)
    >>> str(user)
    '{"id": 1, "name": "John", "email": "john@example.com"}'
    >>> print(f"User: {user}")
    User: {"id": 1, "name": "John", "email": "john@example.com"}
    """
    return self.to_json()

  def __repr__(self) -> str:
    """
    Return a developer-friendly string representation.

    Provides a concise representation showing the class name and
    field values, perfect for debugging and development tools.

    Returns
    -------
    str
        Class name followed by field values in parentheses.

    Examples
    --------
    >>> user = User(id=1, name="John", email="john@example.com")
    >>> repr(user)
    'User({"id": 1, "name": "John", "email": "john@example.com"})'
    >>> user  # In interactive console
    User({"id": 1, "name": "John", "email": "john@example.com"})
    """
    return f"{self.__class__.__name__}({self.to_dict()})"
