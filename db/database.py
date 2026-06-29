from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
engine=create_engine("sqlite:///disaster.db",future=True)
SessionLocal=sessionmaker(bind=engine)
