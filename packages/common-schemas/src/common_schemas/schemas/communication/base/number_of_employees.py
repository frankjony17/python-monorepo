from pydantic import BaseModel, Field


class NumberOfEmployees(BaseModel):
  employees: int = Field(serialization_alias="Employees", description="The number of employees", examples=[10])
