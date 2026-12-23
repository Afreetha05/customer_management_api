from fastapi import FastAPI, HTTPException, Depends
from schemas import Customer, CustomerCreate, CustomerUpdate
from database import Base, engine, get_db
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
import models

app = FastAPI()
Base.metadata.create_all(bind=engine)

@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.get("/customers/", response_model=list[Customer])
def get_customers(db: Session = Depends(get_db)):
    return db.query(models.Customer).all()

@app.get("/customers/{id}", response_model=Customer)
def get_customer_byid(id : int, db: Session = Depends(get_db)):
    customer = db.query(models.Customer).filter(models.Customer.id == id).first()
    if customer:
        return customer
    raise HTTPException(status_code=404, detail="Customer not found")

@app.post("/customers/", response_model=Customer)
def add_customer(new_customer : CustomerCreate, db: Session = Depends(get_db) ):
    s = models.Customer(**new_customer.model_dump())
    if db.query(models.Customer).filter(models.Customer.email == new_customer.email).first():
        raise HTTPException(status_code=409, detail="Email already exists")
    
    try:
        db.add(s)
        db.commit()
        db.refresh(s)
        return s
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Email already exists")

@app.put("/customers/{id}", response_model=Customer)
def update_customer(id:int, customer:CustomerCreate, db: Session = Depends(get_db)):
    existing_customer = db.query(models.Customer).filter(models.Customer.id == id).first()
    if existing_customer:
        existing_customer.name = customer.name
        existing_customer.email = customer.email
        existing_customer.phone_number = customer.phone_number
        db.commit()
        db.refresh(existing_customer)
        return existing_customer  
    raise HTTPException(status_code=404, detail = "Customer not found")

@app.patch("/customers/{id}", response_model=Customer)
def patch_customer(id:int, customer:CustomerUpdate, db: Session = Depends(get_db)):
    existing_customer = db.query(models.Customer).filter(models.Customer.id == id).first()
    if not existing_customer:
        raise HTTPException(status_code=404, detail="Customer not found")
    update_data = customer.model_dump(exclude_unset=True)
    for key, value in update_data.items():
       if key == "email":
        duplicate_customer = db.query(models.Customer).filter(models.Customer.email == value, models.Customer.id != id).first()
        if duplicate_customer:
            raise HTTPException(status_code=409, detail="Email already exists")
       setattr(existing_customer, key, value)
    db.commit()
    db.refresh(existing_customer)
    return existing_customer
   
@app.delete("/customers/{id}")
def delete_customer(id:int, db: Session = Depends(get_db)):
    existing_customer = db.query(models.Customer).filter(models.Customer.id == id).first()
    if existing_customer:
        db.delete(existing_customer)
        db.commit()
        return "Customer deleted successfully"
    raise HTTPException(status_code=404, detail="Customer not found")
          