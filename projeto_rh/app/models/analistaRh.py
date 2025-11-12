from config import db

class Analista(db.Model):
    id = db.Column(db.Integer,primary_key=True)
    nome = db.Column(db.String(50),nullable=False)
    salario = db.Column()

    def dici(self):
        return {'id':self.id,'analista':self.nome}