from pydantic import BaseModel
from datetime import datetime

class Model1Demo(BaseModel):
    id: str
    owner_id: int
    filename: str
    strorage_path: str
    description: str
    department_id: int
    access_level: str
    processing_status: str
    file_size: float
    checksum: bool
    created_at: datetime
    updated_at: datetime
    error_message: str 