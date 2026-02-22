from ..models.modelos_db import Usuario
from sqlmodel import SQLModel, create_engine
#from ..config import configuracion
from rxconfig import config

engine = create_engine(config.DATABASE_URL)
#SQLModel.metadata.create_all(engine)