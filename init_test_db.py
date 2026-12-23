from database import Base, test_engine
import models 

Base.metadata.create_all(bind=test_engine)