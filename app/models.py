from app.db import db

class RequestLog(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    endpoint = db.Column(db.String(50))
    params = db.Column(db.Text)
    result = db.Column(db.Text)
    timestamp = db.Column(db.DateTime)
