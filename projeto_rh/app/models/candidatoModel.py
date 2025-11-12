from config import db

class Colaborador(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(50),nullable=False)
    cargo = db.Column(db.String(100),nullable=False)
    departamento = db.Column(db.String(100),nullable=False)
    