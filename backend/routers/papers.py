from fastapi import APIRouter
from database import connection
from psycopg.rows import dict_row

router = APIRouter(prefix="/api/papers", tags=["Papers"])


@router.get("")
def get_papers():
    with connection() as conn:
        #esto es lo que nos permite ejecutar comandos sobre la base de datos.
        with conn.cursor(row_factory=dict_row) as cur:
            cur.execute("SELECT * FROM papers")
            return cur.fetchall()