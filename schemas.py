from pydantic import BaseModel


class AnimalBase(BaseModel):
    name: str
    species: str
    age: int


class AnimalCreate(AnimalBase):
    pass


class Animal(AnimalBase):
    id: int

    class Config:
        orm_mode = True
