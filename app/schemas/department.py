from pydantic import BaseModel, ConfigDict


class DepartmentResponse(BaseModel):
    department_id: int
    department_name: str

    model_config = ConfigDict(from_attributes=True)