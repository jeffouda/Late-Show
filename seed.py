from app import app, db, Episode, Guest, Appearance
import csv
import os


def run_seeds():
    print(" Seeding database...")

    # Clear old data
    Appearance.query.delete()
    Episode.query.delete()
    Guest.query.delete()
    db.session.commit()

    print("Deleting old data...")

    # Seed Episodes
    episodes = [
        Episode(date="1/11/99", number=1),
        Episode(date="1/12/99", number=2),
        Episode(date="1/13/99", number=3),
        Episode(date="1/14/99", number=4),
        Episode(date="1/15/99", number=5),
    ]
    db.session.add_all(episodes)
    db.session.commit()

    # Seed Guests
    guests = [
        Guest(name="Michael J. Fox", occupation="actor"),
        Guest(name="Sandra Bernhard", occupation="Comedian"),
        Guest(name="Tracey Ullman", occupation="television actress"),
        Guest(name="Bill Murray", occupation="actor"),
        Guest(name="Steve Martin", occupation="comedian"),
    ]
    db.session.add_all(guests)
    db.session.commit()

    # Seed Appearances
    csv_file = "seed.csv" 

    if os.path.exists(csv_file):
        print("Reading from CSV...")
        with open(csv_file, newline="") as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                # Adjust column names based on the actual CSV provided
                a = Appearance(
                    rating=int(row.get("rating", 5)),
                    episode_id=int(row.get("episode_id", 1)),
                    guest_id=int(row.get("guest_id", 1)),
                )
                db.session.add(a)
    else:
        print("CSV not found, using dummy appearance data...")
        appearances = [
            Appearance(rating=4, episode_id=episodes[0].id, guest_id=guests[0].id),
            Appearance(rating=5, episode_id=episodes[1].id, guest_id=guests[2].id),
            Appearance(rating=3, episode_id=episodes[0].id, guest_id=guests[1].id),
            Appearance(rating=5, episode_id=episodes[2].id, guest_id=guests[3].id),
            Appearance(rating=4, episode_id=episodes[3].id, guest_id=guests[4].id),
            Appearance(rating=3, episode_id=episodes[4].id, guest_id=guests[0].id),
            Appearance(rating=5, episode_id=episodes[2].id, guest_id=guests[1].id),
        ]
        db.session.add_all(appearances)

    db.session.commit()
    print("✅ Done seeding!")


if __name__ == "__main__":
    with app.app_context():
        run_seeds()
