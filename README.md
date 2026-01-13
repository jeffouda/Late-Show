# Late Show API

## Description
This is a Flask API for managing episodes, guests, and appearances for the "Late Show". It allows users to view episodes, guests, and create new appearances with ratings.

## Setup
1. Clone the repository.
2. Install dependencies: `pip install -r requirements.txt`
3. Initialize database:
   ```bash
   export FLASK_APP=app.py
   flask db init
   flask db migrate
   flask db upgrade
   ```
4. Seed the database: `python seed.py`
5. Run the server: `python app.py`

## Endpoints
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /episodes | List all episodes |
| GET | /episodes/:id | Get specific episode details |
| DELETE | /episodes/:id | Delete an episode |
| GET | /guests | List all guests |
| POST | /appearances | Create a new appearance (requires rating, guest_id, episode_id) |

## Models
- **Episode**: Has many guests through appearances.
- **Guest**: Has many episodes through appearances.
- **Appearance**: Join table with a rating (1-5).

## Entity Relationship Diagram (ERD)
```
Episode <---< Appearance >---> Guest
```
- **Episode** has a One-to-Many relationship with **Appearance**.
- **Guest** has a One-to-Many relationship with **Appearance**.
- Therefore, **Episode** and **Guest** have a Many-to-Many relationship through **Appearance**.

## Testing
1. Run `python seed.py` to populate your database.
2. Run `python app.py` to start the server.
3. Open your browser to `http://localhost:5000` for the frontend interface.
4. Test the API endpoints using tools like Postman or curl.

## Frontend
The application includes a modern web interface accessible at the root URL that allows users to:
- View all episodes
- Get detailed episode information including appearances
- View all guests
- Create new appearances with validation

## Technologies Used
- Flask
- SQLAlchemy
- Flask-Migrate
- Flask-CORS
- SQLAlchemy-Serializer