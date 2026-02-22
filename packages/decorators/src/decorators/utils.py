import inspect
from collections.abc import Awaitable, Callable
from typing import Any, TypeVar

from errors.http_errors import InternalServerError


def format_func_and_args_name(func, args) -> tuple[str, Any]:
  name = func.__name__
  if args and hasattr(args[0], name):
    func_name = f"{args[0].__class__.__name__}.{name}"
  else:
    func_name = name
  args_repr = [f"{a.__class__.__name__}" if i == 0 and hasattr(a, "__class__") else repr(a) for i, a in enumerate(args)]
  return func_name, args_repr


T = TypeVar("T")


async def bind_arguments(func: Callable[..., Awaitable[T]], *args: Any, **kwargs: Any) -> dict[str, Any]:
  """
  Bind arguments to a function's signature, apply defaults, and raise a detailed error.

  This function is useful for debugging and error handling in cases where it's
  critical to understand the complete set of arguments that led to an error.
  """

  func_name, args_repr = format_func_and_args_name(func, args)
  try:
    # Get the signature of the function.
    signature = inspect.signature(func)

    # Bind the provided arguments to the parameters in the function signature.
    # This will raise a TypeError if there are missing required arguments
    # or an excess of positional arguments.
    bound_args = signature.bind(*args_repr, **kwargs)

    # Apply default values to any parameters that were not provided in the call.
    bound_args.apply_defaults()

  except TypeError as exc:
    error_message = f"Error in binding arguments to function '{func_name}': {str(exc)}"
    raise InternalServerError(details=error_message)

  # Return the full dictionary of arguments, including defaults applied.
  return bound_args.arguments
