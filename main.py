from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from database import get_db, engine, Base
import models
import schemas

# Cria as tabelas no banco de dados (se não existirem)
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Gerenciador de Tarefas API")

@app.get("/")
def read_root():
    return {"message": "Bem-vindo à API de Gerenciamento de Tarefas! Acesse /docs para a documentação."}

@app.post("/tarefas/", response_model=schemas.TarefaResponse, status_code=status.HTTP_201_CREATED)
def criar_tarefa(tarefa: schemas.TarefaCreate, db: Session = Depends(get_db)):
    nova_tarefa = models.Tarefa(**tarefa.model_dump())
    db.add(nova_tarefa)
    db.commit()
    db.refresh(nova_tarefa)
    return nova_tarefa

@app.get("/tarefas/", response_model=List[schemas.TarefaResponse])
def listar_tarefas(db: Session = Depends(get_db)):
    return db.query(models.Tarefa).all()

@app.get("/tarefas/{tarefa_id}", response_model=schemas.TarefaResponse)
def obter_tarefa(tarefa_id: int, db: Session = Depends(get_db)):
    tarefa = db.query(models.Tarefa).filter(models.Tarefa.id == tarefa_id).first()
    if not tarefa:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    return tarefa

@app.put("/tarefas/{tarefa_id}", response_model=schemas.TarefaResponse)
def atualizar_tarefa(tarefa_id: int, tarefa_update: schemas.TarefaUpdate, db: Session = Depends(get_db)):
    tarefa_db = db.query(models.Tarefa).filter(models.Tarefa.id == tarefa_id).first()
    if not tarefa_db:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    
    # Atualiza apenas os campos fornecidos
    dados_update = tarefa_update.model_dump(exclude_unset=True)
    for key, value in dados_update.items():
        setattr(tarefa_db, key, value)
    
    db.commit()
    db.refresh(tarefa_db)
    return tarefa_db

@app.delete("/tarefas/{tarefa_id}", status_code=status.HTTP_204_NO_CONTENT)
def deletar_tarefa(tarefa_id: int, db: Session = Depends(get_db)):
    tarefa_db = db.query(models.Tarefa).filter(models.Tarefa.id == tarefa_id).first()
    if not tarefa_db:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    
    db.delete(tarefa_db)
    db.commit()
    return None
