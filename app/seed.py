from app.core.db import SessionLocal
from app.models.models import Agency, Tour

db = SessionLocal()

if not db.query(Agency).first():
    agency1 = Agency(name="Global Travel", country="Kazakhstan", established_year=2005)
    agency2 = Agency(name="Sky Tour", country="Turkey", established_year=2012)

    db.add_all([agency1, agency2])
    db.commit()

    db.refresh(agency1)
    db.refresh(agency2)

    tours = [
        Tour(destination="Dubai", price=1500, agency_id=agency1.id),
        Tour(destination="Paris", price=2200, agency_id=agency1.id),
        Tour(destination="Istanbul", price=900, agency_id=agency2.id),
    ]

    db.add_all(tours)
    db.commit()

db.close()
print("Seeding completed successfully")