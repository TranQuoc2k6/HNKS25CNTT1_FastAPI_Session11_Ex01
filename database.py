
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base,sessionmaker

DATABASE_URL = "mysql+pymysql://root:03022007@localhost:3306/b1ss11_db"

engine = create_engine(DATABASE_URL)

LocalSession = sessionmaker(autoflush=False,autocommit=False,bind=engine)

Base = declarative_base()