from flask import Flask, jsonify, request
from flask_jwt_extended import JWTManager, jwt_required, get_jwt_identity
from database.database import  Base, engine, SessionLocal
from models.models import Note
from auth.auth import auth_bp

app = Flask(__name__)
app.config["JWT_SECRET_KEY"] = "super-secret-key"

jwt = JWTManager(app)

Base.metadata.create_all(bind=engine)
app.register_blueprint(auth_bp)


@app.post("/notes")
@jwt_required()
def create_note():
    user_id = get_jwt_identity()
    data = request.json

    db = SessionLocal()
    note = Note(content=data["content"], owner_id=user_id)

    db.add(note)
    db.commit()
    db.refresh(note)

    return jsonify({"id": note.id, "content": note.content}), 201


@app.get("/notes")
@jwt_required()
def list_notes():
    user_id = get_jwt_identity()
    db = SessionLocal()

    notes = db.query(Note).filter_by(owner_id=user_id).all()
    return jsonify([{"id": n.id, "content": n.content} for n in notes])


if __name__ == "__main__":
    app.run(debug=True)
