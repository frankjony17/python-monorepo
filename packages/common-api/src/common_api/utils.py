import mimetypes
from typing import Tuple

from errors.http_errors import HTTPBadRequestError
from fastapi import File, UploadFile


def prepare_attachment(filename: str, content: bytes) -> Tuple[str, Tuple[str, bytes, str | None]]:
  """
  Prepares a single attachment for email transmission.

  Args:
      filename: The name of the file.
      content: The raw byte content of the file.

  Returns:
      A formatted tuple compatible with Mailgun attachments.
  """
  mime_type, _ = mimetypes.guess_type(filename)
  mime_type = mime_type or "application/octet-stream"

  return ("attachment", (filename, content, mime_type))


def get_attachments_not_required(
  attachments: list[UploadFile] | None = File(default=None, description="Attachments to send"),
) -> list[UploadFile] | None:
  """
  Processes optional email attachments from the request.

  Args:
      attachments: A list of uploaded files.

  Returns:
      A list of prepared attachment tuples.
  """
  if not attachments:
    return None

  result: list[UploadFile] = []

  for attachment in attachments:
    if not attachment.filename:
      raise HTTPBadRequestError(details="Filename must be provided.")
    file_content = attachment.file.read()
    result.append(prepare_attachment(attachment.filename, file_content))

  return result
