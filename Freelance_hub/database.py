from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

MY_SQL_URL = "sqlite:///./Items.db"

engine = create_engine(MY_SQL_URL, connect_args={'check_same_thread': False})
session_local = sessionmaker(bind=engine)
Base = declarative_base()