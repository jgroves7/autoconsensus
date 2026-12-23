from typing import Annotated

from fastapi import Depends
from sqlalchemy.orm import Session

from .db import get_db

DB = get_db
DBSession = Annotated[Session, Depends(DB)]

