from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

import schemas
import models
import db
import service


models.Base.metadata.create_all(bind=db.engine)

app = FastAPI(title="Matriculacion Vehicular")

def get_matricula_service(db: Session = Depends(db.get_db)):
    return service.MatriculaService(db)


@app.get("/api/matriculas", response_model=List[schemas.MatriculaResponse])
def read_matriculas(
    service: service.MatriculaService = Depends(get_matricula_service)
):
    return service.get_all()


@app.get("/api/matriculas/{placa}", response_model=schemas.MatriculaResponse)
def read_matricula(
    placa: str,
    service: service.MatriculaService = Depends(get_matricula_service)
):
    db_matricula = service.get_by_placa(placa)
    if db_matricula is None:
        raise HTTPException(status_code=404, detail="Matricula no encontrada")
    return db_matricula


@app.post("/api/matriculas",response_model=schemas.MatriculaResponse,status_code=status.HTTP_201_CREATED)
def create_matricula(
    matricula: schemas.MatriculaCreate,
    service: service.MatriculaService = Depends(get_matricula_service)
):
    return service.create(matricula)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
