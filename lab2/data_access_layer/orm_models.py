from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Float

from data_access_layer.db_context import Base


class AppEntity(Base):

    __tablename__ = "applications"

    id = Column(Integer, primary_key=True)

    title = Column(String)
    category = Column(String)
    developer = Column(String)

    rating = Column(Float)

    downloads = Column(Integer)
