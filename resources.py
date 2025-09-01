from flask_restful import Resource, reqparse
from models import db, Agenda, Todo, Note
from datetime import datetime

# --- Parsers ---
agenda_parser = reqparse.RequestParser()
agenda_parser.add_argument("title", required=True)
agenda_parser.add_argument("description")
agenda_parser.add_argument("location")
agenda_parser.add_argument("start_time", required=True)
agenda_parser.add_argument("end_time")

todo_parser = reqparse.RequestParser()
todo_parser.add_argument("title", required=True)
todo_parser.add_argument("description")
todo_parser.add_argument("location")
todo_parser.add_argument("due_date")
todo_parser.add_argument("is_done", type=bool, default=False)

note_parser = reqparse.RequestParser()
note_parser.add_argument("title", required=True)
note_parser.add_argument("description")
note_parser.add_argument("location")
note_parser.add_argument("content_markdown", required=True)


# --- Agenda Resources ---
class AgendaListResource(Resource):
    def get(self):
        agendas = Agenda.query.order_by(Agenda.start_time.desc()).all()
        return [serialize_agenda(a) for a in agendas]

    def post(self):
        data = agenda_parser.parse_args()
        agenda = Agenda(
            title=data["title"],
            description=data.get("description", ""),
            location=data.get("location", ""),
            start_time=datetime.fromisoformat(data["start_time"]),
            end_time=datetime.fromisoformat(data["end_time"]) if data.get("end_time") else None,
        )
        db.session.add(agenda)
        db.session.commit()
        return serialize_agenda(agenda), 201


class AgendaResource(Resource):
    def get(self, item_id):
        agenda = Agenda.query.get_or_404(item_id)
        return serialize_agenda(agenda)

    def put(self, item_id):
        agenda = Agenda.query.get_or_404(item_id)
        data = agenda_parser.parse_args()
        agenda.title = data["title"]
        agenda.description = data.get("description", "")
        agenda.location = data.get("location", "")
        agenda.start_time = datetime.fromisoformat(data["start_time"])
        agenda.end_time = datetime.fromisoformat(data["end_time"]) if data.get("end_time") else None
        db.session.commit()
        return serialize_agenda(agenda)

    def delete(self, item_id):
        agenda = Agenda.query.get_or_404(item_id)
        db.session.delete(agenda)
        db.session.commit()
        return {"message": "Agenda deleted"}


# --- Todo Resources ---
class TodoListResource(Resource):
    def get(self):
        todos = Todo.query.order_by(Todo.created_at.desc()).all()
        return [serialize_todo(t) for t in todos]

    def post(self):
        data = todo_parser.parse_args()
        todo = Todo(
            title=data["title"],
            description=data.get("description", ""),
            location=data.get("location", ""),
            due_date=datetime.fromisoformat(data["due_date"]) if data.get("due_date") else None,
            is_done=data["is_done"],
        )
        db.session.add(todo)
        db.session.commit()
        return serialize_todo(todo), 201


class TodoResource(Resource):
    def get(self, item_id):
        todo = Todo.query.get_or_404(item_id)
        return serialize_todo(todo)

    def put(self, item_id):
        todo = Todo.query.get_or_404(item_id)
        data = todo_parser.parse_args()
        todo.title = data["title"]
        todo.description = data.get("description", "")
        todo.location = data.get("location", "")
        todo.due_date = datetime.fromisoformat(data["due_date"]) if data.get("due_date") else None
        todo.is_done = data["is_done"]
        db.session.commit()
        return serialize_todo(todo)

    def delete(self, item_id):
        todo = Todo.query.get_or_404(item_id)
        db.session.delete(todo)
        db.session.commit()
        return {"message": "Todo deleted"}


# --- Note Resources ---
class NoteListResource(Resource):
    def get(self):
        notes = Note.query.order_by(Note.created_at.desc()).all()
        return [serialize_note(n) for n in notes]

    def post(self):
        data = note_parser.parse_args()
        note = Note(
            title=data["title"],
            description=data.get("description", ""),
            location=data.get("location", ""),
            content_markdown=data["content_markdown"],
        )
        db.session.add(note)
        db.session.commit()
        return serialize_note(note), 201


class NoteResource(Resource):
    def get(self, item_id):
        note = Note.query.get_or_404(item_id)
        return serialize_note(note)

    def put(self, item_id):
        note = Note.query.get_or_404(item_id)
        data = note_parser.parse_args()
        note.title = data["title"]
        note.description = data.get("description", "")
        note.location = data.get("location", "")
        note.content_markdown = data["content_markdown"]
        db.session.commit()
        return serialize_note(note)

    def delete(self, item_id):
        note = Note.query.get_or_404(item_id)
        db.session.delete(note)
        db.session.commit()
        return {"message": "Note deleted"}


# --- Serializers ---
def serialize_agenda(agenda):
    return {
        "id": agenda.id,
        "title": agenda.title,
        "description": agenda.description,
        "location": agenda.location,
        "start_time": agenda.start_time.isoformat(),
        "end_time": agenda.end_time.isoformat() if agenda.end_time else None,
    }

def serialize_todo(todo):
    return {
        "id": todo.id,
        "title": todo.title,
        "description": todo.description,
        "location": todo.location,
        "due_date": todo.due_date.isoformat() if todo.due_date else None,
        "is_done": todo.is_done,
    }

def serialize_note(note):
    return {
        "id": note.id,
        "title": note.title,
        "description": note.description,
        "location": note.location,
        "content_markdown": note.content_markdown,
    }
