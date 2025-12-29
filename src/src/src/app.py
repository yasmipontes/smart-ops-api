from flask import Flask, jsonify, request
from config import Config
from models import db, Operator, OperationLog

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)

# Cria tabelas ao iniciar (apenas para este MVP)
with app.app_context():
    db.create_all()

@app.route('/api/operators', methods=['POST'])
def create_operator():
    data = request.get_json()
    op = Operator(name=data.get('name'), role=data.get('role'))
    db.session.add(op)
    db.session.commit()
    return jsonify(op.to_dict()), 201

@app.route('/api/logs', methods=['GET'])
def get_logs():
    logs = OperationLog.query.all()
    # Exemplo simples de retorno
    return jsonify([log.to_dict() for log in logs]), 200

if __name__ == '__main__':
    app.run(debug=True, port=5000)