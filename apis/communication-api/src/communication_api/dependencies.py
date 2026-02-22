from typing import Annotated

from fastapi import Depends

from communication_api.company_emails.service import CompanyEmailService
from communication_api.employee_emails.service import EmployeeEmailService
from communication_api.observability.service import ObservabilityEmailService

CompanyEmailServiceDependency = Annotated[CompanyEmailService, Depends(lambda: CompanyEmailService())]
EmployeeEmailServiceDependency = Annotated[EmployeeEmailService, Depends(lambda: EmployeeEmailService())]
ObservabilityEmailServiceDependency = Annotated[ObservabilityEmailService, Depends(lambda: ObservabilityEmailService())]
