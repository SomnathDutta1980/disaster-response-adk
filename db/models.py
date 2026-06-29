from sqlalchemy.orm import DeclarativeBase,Mapped,mapped_column
class Base(DeclarativeBase):pass
class Incident(Base):
    __tablename__="incidents"
    id:Mapped[int]=mapped_column(primary_key=True)
    description:Mapped[str]
    severity:Mapped[str]
