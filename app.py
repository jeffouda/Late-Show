from flask import Flask, request, jsonify, render_template, make_response
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_cors import CORS
from sqlalchemy import MetaData
from sqlalchemy.orm import validates
from sqlalchemy.ext.associationproxy import association_proxy
from sqlalchemy_serializer import SerializerMixin

app = Flask(__name__)
CORS(app)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///lateshow.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

metadata = MetaData(
    naming_convention={
        "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
    }
)

db = SQLAlchemy(app, metadata=metadata)
migrate = Migrate(app, db)

# Models will be defined here


class Episode(db.Model, SerializerMixin):
    __tablename__ = "episodes"

    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.String, nullable=False)
    number = db.Column(db.Integer, nullable=False)

    appearances = db.relationship(
        "Appearance", back_populates="episode", cascade="all, delete-orphan"
    )
    guests = association_proxy("appearances", "guest")

    serialize_rules = ("-appearances.episode",)

    def __repr__(self):
        return f"<Episode {self.id} {self.number}>"


class Guest(db.Model, SerializerMixin):
    __tablename__ = "guests"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)
    occupation = db.Column(db.String, nullable=False)

    appearances = db.relationship(
        "Appearance", back_populates="guest", cascade="all, delete-orphan"
    )
    episodes = association_proxy("appearances", "episode")

    serialize_rules = ("-appearances.guest",)

    def __repr__(self):
        return f"<Guest {self.id} {self.name}>"


class Appearance(db.Model, SerializerMixin):
    __tablename__ = "appearances"

    id = db.Column(db.Integer, primary_key=True)
    rating = db.Column(db.Integer, nullable=False)
    episode_id = db.Column(db.Integer, db.ForeignKey("episodes.id"), nullable=False)
    guest_id = db.Column(db.Integer, db.ForeignKey("guests.id"), nullable=False)

    episode = db.relationship("Episode", back_populates="appearances")
    guest = db.relationship("Guest", back_populates="appearances")

    serialize_rules = ("-episode.appearances", "-guest.appearances")

    @validates("rating")
    def validate_rating(self, key, rating):
        if not (1 <= rating <= 5):
            raise ValueError("Rating must be between 1 and 5")
        return rating

    def __repr__(self):
        return f"<Appearance {self.id} Rating: {self.rating}>"


# Routes


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/episodes", methods=["GET"])
def get_episodes():
    episodes = Episode.query.all()
    episodes_dict = [e.to_dict(only=("id", "date", "number")) for e in episodes]
    return make_response(jsonify(episodes_dict), 200)


@app.route("/episodes/<int:id>", methods=["GET"])
def get_episode(id):
    episode = Episode.query.filter_by(id=id).first()

    if not episode:
        return make_response(jsonify({"error": "Episode not found"}), 404)

    return make_response(jsonify(episode.to_dict()), 200)


@app.route("/episodes/<int:id>", methods=["DELETE"])
def delete_episode(id):
    episode = Episode.query.filter_by(id=id).first()

    if not episode:
        return make_response(jsonify({"error": "Episode not found"}), 404)

    db.session.delete(episode)
    db.session.commit()

    return make_response(jsonify({"message": "Episode deleted successfully"}), 200)


@app.route("/guests", methods=["GET"])
def get_guests():
    guests = Guest.query.all()
    guests_dict = [g.to_dict(only=("id", "name", "occupation")) for g in guests]
    return make_response(jsonify(guests_dict), 200)


@app.route("/appearances", methods=["POST"])
def create_appearance():
    data = request.get_json()

    try:
        new_appearance = Appearance(
            rating=data["rating"],
            episode_id=data["episode_id"],
            guest_id=data["guest_id"],
        )
        db.session.add(new_appearance)
        db.session.commit()

        return make_response(jsonify(new_appearance.to_dict()), 201)

    except ValueError as e:
        return make_response(jsonify({"errors": ["validation errors"]}), 400)
    except Exception as e:
        return make_response(jsonify({"errors": ["validation errors"]}), 400)


if __name__ == "__main__":
    app.run(debug=True)
