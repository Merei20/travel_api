from sqlalchemy.orm import Session
from app.models.models import Agency
from app.schemas.schemas import AgencyCreate


def get_all_agencies(db: Session):
    return db.query(Agency).all()


def get_agency_by_id(db: Session, agency_id: int):
    return db.query(Agency).filter(Agency.id == agency_id).first()


def create_agency(db: Session, agency_data: AgencyCreate):
    agency = Agency(
        name=agency_data.name,
        country=agency_data.country,
        established_year=agency_data.established_year
    )
    db.add(agency)
    db.commit()
    db.refresh(agency)
    return agency