from pydantic import BaseModel


class AgencyCreate(BaseModel):
    name: str
    country: str
    established_year: int


class AgencyResponse(BaseModel):
    id: int
    name: str
    country: str
    established_year: int

    class Config:
        from_attributes = True