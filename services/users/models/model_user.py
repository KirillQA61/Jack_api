from pydantic import BaseModel
from uuid import UUID
from typing import Optional, List

class UserResponse(BaseModel):

        email: str
        is_active: bool
        is_superuser: bool
        full_name: str
        id: UUID
