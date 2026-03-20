from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.db import get_db
from app.models.models import Agency
from app.schemas.schemas import AgencyCreate, AgencyResponse

router = APIRouter(prefix="/agencies", tags=["Agencies"])


@router.get("/", response_model=list[AgencyResponse])
def get_agencies(db: Session = Depends(get_db)):
    return db.query(Agency).all()


@router.get("/{agency_id}", response_model=AgencyResponse)
def get_agency(agency_id: int, db: Session = Depends(get_db)):
    agency = db.query(Agency).filter(Agency.id == agency_id).first()
    if not agency:
        raise HTTPException(status_code=404, detail="Not found")
    return agency


@router.post("/", response_model=AgencyResponse)
def create_agency(agency: AgencyCreate, db: Session = Depends(get_db)):
    new_agency = Agency(
        name=agency.name,
        country=agency.country,
        established_year=agency.established_year
    )
    db.add(new_agency)
    db.commit()
    db.refresh(new_agency)
    return new_agency