from common_api.responses import responses
from fastapi import APIRouter

from communication_api.employee_emails.api.v1 import send_employee_email

api_router = APIRouter(responses=responses)

api_router.include_router(send_employee_email.router, prefix="/send-email")
