from schema import *
from models import * 
from sqlalchemy.orm import Session

def add_slot(new_slot:CreateSlot,db:Session):
    check = db.query(Parking).filter(Parking.slot_code==new_slot.slot_code).first()
    if check:
        return None
    new_parking = Parking(
        slot_code = new_slot.slot_code,
        zone_name = new_slot.zone_name,
        max_weight = new_slot.max_weight
    )
    db.add(new_parking)
    db.commit()
    db.refresh(new_parking)
    return new_parking

def show_all(db:Session):
    return db.query(Parking).all()

def show_through_id(slot_id:int,db:Session):
    check = db.query(Parking).filter(Parking.id == slot_id).first()
    if not check:
        return None
    return check 