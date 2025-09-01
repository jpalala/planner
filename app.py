from flask import Flask
from flask_restful import Api
from models import db
from resources import (
    AgendaListResource, AgendaResource,
    TodoListResource, TodoResource,
    NoteListResource, NoteResource
)

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)
api = Api(app)

# Routes
api.add_resource(AgendaListResource, "/api/agendas")
api.add_resource(AgendaResource, "/api/agendas/<int:item_id>")
api.add_resource(TodoListResource, "/api/todos")
api.add_resource(TodoResource, "/api/todos/<int:item_id>")
api.add_resource(NoteListResource, "/api/notes")
api.add_resource(NoteResource, "/api/notes/<int:item_id>")

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
