from fastapi import FastAPI, Depends, HTTPException
from typing import List
from sqlalchemy.orm import Session

import models, schemas, crud
from database import engine, get_db

models.Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.get("/", tags=["root"])
async def root():
    return {"message": "API de Animales con FastAPI y SQLAlchemy"}


@app.get("/animals/", response_model=List[schemas.Animal])
def get_animals(db: Session = Depends(get_db)):
    return crud.get_animals(db)


@app.get("/animals/{animal_id}", response_model=schemas.Animal)
def get_animal_by_id(animal_id: int, db: Session = Depends(get_db)):
    animal = crud.get_animal(db, animal_id)
    if animal is None:
        raise HTTPException(status_code=404, detail="Animal no encontrado")
    return animal


@app.post("/animals/", response_model=schemas.Animal)
def create_animal(animal: schemas.AnimalCreate, db: Session = Depends(get_db)):
    return crud.create_animal(db, animal)


@app.put("/animals/{animal_id}", response_model=schemas.Animal)
def update_animal(animal_id: int, updated_animal: schemas.AnimalCreate, db: Session = Depends(get_db)):
    animal = crud.update_animal(db, animal_id, updated_animal)
    if animal is None:
        raise HTTPException(status_code=404, detail="Animal no encontrado")
    return animal


@app.delete("/animals/{animal_id}")
def delete_animal(animal_id: int, db: Session = Depends(get_db)):
    ok = crud.delete_animal(db, animal_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Animal no encontrado")
    return {"message": "Animal eliminado"}
