from pydantic import BaseModel
from typing import Optional

class MatriculaCreate(BaseModel):
    placa: str
    propietario: str
    marca: str
    fabricacion: int
    valorComercial: float


class MatriculaResponse(BaseModel):
    placa: str
    propietario: str
    marca: str
    fabricacion: int
    valorComercial: float
    impuesto: float
    codigoRevision: str

    class Config:
        from_attributes = True

