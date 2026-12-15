from pydantic import BaseModel
import email

class SignUp(BaseModel):
    id: int
    name: str
    e_mail: email
    
