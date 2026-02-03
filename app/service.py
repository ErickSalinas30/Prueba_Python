from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from repository import MatriculaRepository
import schemas
import models


class MatriculaService:
    def __init__(self, db: Session):
        self.repo = MatriculaRepository(db)

    def get_all(self):
        return self.repo.find_all()

    def get_by_placa(self, placa: str):
        return self.repo.find_by_placa(placa)

    def create(self, matricula_data: schemas.MatriculaCreate):

        if len(matricula_data.placa) < 4 or matricula_data.placa[3] != "-":
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="El simbolo (-) debe ir despues de los 3 primeros caracteres"
            )


        impuesto = matricula_data.valorComercial * 0.025

        if matricula_data.fabricacion < 2010:
            impuesto += impuesto * 0.10

        if matricula_data.marca[0].lower() in ["a", "e", "i", "o", "u"]:
            impuesto -= 30.0

        if impuesto < 0:
            impuesto = 0.0

        # Generación de código de revisión
        codigo_revision = (
            matricula_data.placa[:3] +
            str(len(matricula_data.propietario)) +
            str(matricula_data.fabricacion)[-1]
        )

        matricula = models.Matricula(
            **matricula_data.model_dump(),
            impuesto=impuesto,
            codigoRevision=codigo_revision
        )

        return self.repo.save(matricula)
