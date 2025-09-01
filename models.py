from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class BaseItem(db.Model):
    __abstract__ = True

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, default="")
    location = db.Column(db.String(255), default="")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class Agenda(BaseItem):
    start_time = db.Column(db.DateTime, nullable=False)
    end_time = db.Column(db.DateTime)


class Todo(BaseItem):
    due_date = db.Column(db.DateTime)
    is_done = db.Column(db.Boolean, default=False)


class Note(BaseItem):
    content_markdown = db.Column(db.Text, nullable=False)
