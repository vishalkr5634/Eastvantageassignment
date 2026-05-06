import logging
import math

from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy import Column, Float, Integer, String
from sqlalchemy.orm import Session

from database import Base, engine, get_db
from models import AddressCreate, AddressDB, AddressUpdate

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s - %(message)s",
)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Address Book API",
    description="A minimal FastAPI address book app that stores address coordinates in SQLite.",
    version="1.0.0",
)


class Address(Base):
    __tablename__ = "addresses"
    id = Column(Integer, primary_key=True, index=True)
    label = Column(String(100), nullable=False)
    street = Column(String(150), nullable=False)
    city = Column(String(100), nullable=False)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)


Base.metadata.create_all(bind=engine)


def haversine_distance(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Return the great-circle distance between two points in kilometers."""
    radius_km = 6371.0
    lat1_rad = math.radians(lat1)
    lon1_rad = math.radians(lon1)
    lat2_rad = math.radians(lat2)
    lon2_rad = math.radians(lon2)
    dlat = lat2_rad - lat1_rad
    dlon = lon2_rad - lon1_rad
    a = math.sin(dlat / 2) ** 2 + math.cos(lat1_rad) * math.cos(lat2_rad) * math.sin(dlon / 2) ** 2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return radius_km * c


@app.post("/addresses/", response_model=AddressDB, status_code=201)
def create_address(address_in: AddressCreate, db: Session = Depends(get_db)):
    """Create a new address record and save it to SQLite."""
    db_address = Address(**address_in.dict())
    db.add(db_address)
    db.commit()
    db.refresh(db_address)
    logger.info("Created address id=%s label=%s", db_address.id, db_address.label)
    return db_address


@app.get("/addresses/", response_model=list[AddressDB])
def list_addresses(db: Session = Depends(get_db)):
    """Retrieve all addresses from the database."""
    return db.query(Address).all()


@app.get("/addresses/{address_id}", response_model=AddressDB)
def get_address(address_id: int, db: Session = Depends(get_db)):
    """Retrieve an address by its numeric id."""
    address = db.query(Address).filter(Address.id == address_id).first()
    if not address:
        raise HTTPException(status_code=404, detail="Address not found")
    return address


@app.put("/addresses/{address_id}", response_model=AddressDB)
def update_address(address_id: int, address_update: AddressUpdate, db: Session = Depends(get_db)):
    """Update an existing address record."""
    address = db.query(Address).filter(Address.id == address_id).first()
    if not address:
        raise HTTPException(status_code=404, detail="Address not found")
    updates = address_update.dict(exclude_unset=True)
    for field, value in updates.items():
        setattr(address, field, value)
    db.commit()
    db.refresh(address)
    logger.info("Updated address id=%s fields=%s", address_id, list(updates.keys()))
    return address


@app.delete("/addresses/{address_id}", status_code=204)
def delete_address(address_id: int, db: Session = Depends(get_db)):
    """Delete an address by id."""
    address = db.query(Address).filter(Address.id == address_id).first()
    if not address:
        raise HTTPException(status_code=404, detail="Address not found")
    db.delete(address)
    db.commit()
    logger.info("Deleted address id=%s", address_id)
    return None


@app.get("/addresses/search/", response_model=list[AddressDB])
def search_addresses(
    latitude: float = Query(..., ge=-90, le=90),
    longitude: float = Query(..., ge=-180, le=180),
    distance_km: float = Query(..., gt=0),
    db: Session = Depends(get_db),
):
    """Return addresses within a given distance from the provided coordinates."""
    addresses = db.query(Address).all()
    results = [
        address
        for address in addresses
        if haversine_distance(latitude, longitude, address.latitude, address.longitude) <= distance_km
    ]
    logger.info(
        "Search near latitude=%s longitude=%s within=%s km returned=%s addresses",
        latitude,
        longitude,
        distance_km,
        len(results),
    )
    return results
