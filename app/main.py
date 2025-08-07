from flask import Flask, request, jsonify
from flask_jwt_extended import JWTManager, jwt_required
from app.cache import cache
from app.db import db
from app.models import RequestLog
from app.utils import compute_fibonacci, compute_factorial
from app.auth import auth_blueprint
from datetime import datetime
import os

app = Flask(__name__)

# Configs
app.config["JWT_SECRET_KEY"] = "super-secret-key"
app.config["CACHE_TYPE"] = "RedisCache"
app.config["CACHE_REDIS_HOST"] = os.getenv("CACHE_REDIS_HOST", "redis")
app.config["CACHE_REDIS_PORT"] = 6379
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///requests.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# Initialize
cache.init_app(app)
db.init_app(app)
jwt = JWTManager(app)
app.register_blueprint(auth_blueprint)

with app.app_context():
    db.create_all()

# Logging
def log_request(endpoint, params, result):
    entry = RequestLog(endpoint=endpoint, params=str(params), result=str(result), timestamp=datetime.utcnow())
    db.session.add(entry)
    db.session.commit()

# Routes
@app.route("/pow")
@jwt_required()
@cache.cached(timeout=60, query_string=True)
def calc_pow():
    base = request.args.get("base", type=float)
    exp = request.args.get("exp", type=float)
    result = pow(base, exp)
    log_request("/pow", {"base": base, "exp": exp}, result)
    return jsonify({"operation": "pow", "result": result})

@app.route("/fibonacci")
@jwt_required()
@cache.cached(timeout=60, query_string=True)
def calc_fib():
    n = request.args.get("n", type=int)
    result = compute_fibonacci(n)
    log_request("/fibonacci", {"n": n}, result)
    return jsonify({"operation": "fibonacci", "result": result})

@app.route("/factorial")
@jwt_required()
@cache.cached(timeout=60, query_string=True)
def calc_fact():
    n = request.args.get("n", type=int)
    result = compute_factorial(n)
    log_request("/factorial", {"n": n}, result)
    return jsonify({"operation": "factorial", "result": result})
@app.route("/")
def index():
    return jsonify({"message": "Math microservice is running!"})


# Run
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
