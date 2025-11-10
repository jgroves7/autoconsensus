from fastapi import Depends
from .db import get_db

def DB(dep = Depends(get_db)):
    return dep

