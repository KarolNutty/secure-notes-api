from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token
from database.database import SessionLocal
from models.models import User

auth_bp = Blueprint("auth", __name__, url_prefix="/auth")

@auth_bp.post("/register")
def register():
    data = request.json
    db = SessionLocal()

    if db.query(User).filter_by(email=data["email"]).first():
        return jsonify({"error": "Email já registrado"}), 400

    user = User(email=data["email"])
    user.set_password(data["password"])

    db.add(user)
    db.commit()
    db.refresh(user)

    return jsonify({"message": "Usuário criado com sucesso"}), 201


@auth_bp.post("/login")
def login():
    data = request.json
    db = SessionLocal()

    user = db.query(User).filter_by(email=data["email"]).first()
    if not user or not user.check_password(data["password"]):
        return jsonify({"error": "Credenciais inválidas"}), 401

    token = create_access_token(identity=user.id)
    return jsonify({"access_token": token})
