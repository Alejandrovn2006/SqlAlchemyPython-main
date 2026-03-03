from sqlalchemy.orm import Session
import models, schemas


def get_animals(db: Session):
    return db.query(models.Animal).all()


def get_animal(db: Session, animal_id: int):
    return db.query(models.Animal).filter(models.Animal.id == animal_id).first()


def create_animal(db: Session, animal: schemas.AnimalCreate):
    db_animal = models.Animal(name=animal.name, species=animal.species, age=animal.age)
    db.add(db_animal)
    db.commit()
    db.refresh(db_animal)
    return db_animal


def update_animal(db: Session, animal_id: int, animal: schemas.AnimalCreate):
    db_animal = get_animal(db, animal_id)
    if not db_animal:
        return None
    db_animal.name = animal.name
    db_animal.species = animal.species
    db_animal.age = animal.age
    db.commit()
    db.refresh(db_animal)
    return db_animal


def delete_animal(db: Session, animal_id: int):
    db_animal = get_animal(db, animal_id)
    if not db_animal:
        return False
    db.delete(db_animal)
    db.commit()
    return True
