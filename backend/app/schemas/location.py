from pydantic import BaseModel


class LocationCreate(BaseModel):
    name: str
    address: str | None = None
    contact_info: str | None = None


class LocationUpdate(BaseModel):
    name: str | None = None
    address: str | None = None
    contact_info: str | None = None


class LocationResponse(BaseModel):
    id: int
    name: str
    address: str | None
    contact_info: str | None

    model_config = {"from_attributes": True}


class TableCreate(BaseModel):
    name: str


class TableResponse(BaseModel):
    id: int
    location_id: int
    name: str

    model_config = {"from_attributes": True}


class DivisionLocationCreate(BaseModel):
    division_id: int
    location_id: int
    is_default: bool = False


class DivisionLocationResponse(BaseModel):
    id: int
    division_id: int
    location_id: int
    is_default: bool

    model_config = {"from_attributes": True}
