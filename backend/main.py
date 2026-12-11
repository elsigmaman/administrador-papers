from fastapi import FastAPI
from routers import papers
#punto de entrada del backend
app = FastAPI(title="Administrador Papers")

#Entrega los endpoints definidos en papers.py
app.include_router(papers.router)