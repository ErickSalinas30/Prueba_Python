from sqlalchemy import Column, String, Integer, Float
from db import Base

class Matricula(Base):
    __tablename__ = "matriculas"

    placa = Column(String, primary_key=True, index=True)
    propietario = Column(String, nullable=False)
    marca = Column(String, nullable=False)
    fabricacion = Column(Integer, nullable=False)
    valorComercial = Column(Float, nullable=False)

    impuesto = Column(Float, nullable=False)
    codigoRevision = Column(String, nullable=False)
