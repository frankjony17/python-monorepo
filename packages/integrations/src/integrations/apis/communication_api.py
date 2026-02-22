"""
Communication integration for interacting with the communication service.
"""

from integrations.integration_base import BaseIntegration


class CommunicationAPI(BaseIntegration):
  pass
  # async def send_relationship_person_onboarding_email(self, email: str, company_name: str, user_name: str) -> None:
  #   """Send onboarding email to relationship person."""

  #   await self.http.request(
  #     method=R.POST,
  #     path=f"/send-email/relationship-person-onboarding/{email}",
  #     json={
  #       "company_name": company_name,
  #       "user_name": user_name,
  #     },
  #   )
