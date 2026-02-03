from sqlalchemy import Column, String
from db import Base

class Matricula(Base):
    __tablename__ = "matriculas"

    placa = Column(String, primary_key=True, index=True)
    propietario = Column(String, nullable=False)
    marca = Column(String, nullable = False)
    fabricacion = Column(int, nullable = False)
    valorComercial = Column(float, nullable= False)

    impuesto = Column(float, nullable = False)
    codigoRevision = Column(String, nullable = False) 