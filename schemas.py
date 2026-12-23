from pydantic import BaseModel, EmailStr

class Customer(BaseModel):
    name : str
    email : EmailStr
    phone_number : str | None = None

class CustomerCreate(BaseModel):
    name : str
    email : EmailStr
    phone_number : str | None = None

class CustomerUpdate(BaseModel):
    name : str | None = None
    email : EmailStr | None = None
    phone_number : str | None = None