from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

# Classe Base (OOP)
class BaseModel(db.Model):
    __abstract__ = True
    id = db.Column(db.Integer, primary_key=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}

# Tabela de Operadores
class Operator(BaseModel):
    __tablename__ = 'operators'
    name = db.Column(db.String(100), nullable=False)
    role = db.Column(db.String(50), default='Standard')
    # Relacionamento
    logs = db.relationship('OperationLog', backref='operator', lazy=True)

# Tabela de Logs
class OperationLog(BaseModel):
    __tablename__ = 'operation_logs'
    description = db.Column(db.String(200), nullable=False)
    operator_id = db.Column(db.Integer, db.ForeignKey('operators.id'), nullable=False)