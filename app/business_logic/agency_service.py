from sqlalchemy.orm import Session
from app.data_access.agency_repository import (
    get_all_agencies,
    get_agency_by_id,
    create_agency
)
from app.schemas.schemas import AgencyCreate


def get_agencies_service(db: Session):
    return get_all_agencies(db)


def get_agency_service(db: Session, agency_id: int):
    return get_agency_by_id(db, agency_id)


def create_agency_service(db: Session, agency_data: AgencyCreate):
    return create_agency(db, agency_data)