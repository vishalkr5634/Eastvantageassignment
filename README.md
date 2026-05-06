# Address Book API Assignment

This project implements the PDF assignment exactly:
- Create an address book API using FastAPI
- Allow users to create, update, and delete addresses
- Store address coordinates in SQLite
- Validate coordinates before saving
- Provide a search endpoint for addresses within a given distance from coordinates
- Use FastAPI's built-in Swagger UI only; no separate GUI is required

## Files
- `main.py` - FastAPI routes, search logic, and logging
- `database.py` - SQLite setup and SQLAlchemy session management
- `models.py` - Pydantic request and response models with validation
- `requirements.txt` - Required dependencies
- `.gitignore` - ignore generated database and Python cache files

## Required libraries
- `fastapi`
- `uvicorn`
- `sqlalchemy`

## Run the app
1. Install dependencies:

```bash
python -m pip install -r requirements.txt
```

2. Start the application:

```bash
uvicorn main:app --reload
```

3. Open the API docs in your browser:

- http://127.0.0.1:8000/docs
- http://127.0.0.1:8000/redoc

## API endpoints
- `POST /addresses/` — create an address
- `GET /addresses/` — list all addresses
- `GET /addresses/{id}` — get one address by id
- `PUT /addresses/{id}` — update an address
- `DELETE /addresses/{id}` — delete an address
- `GET /addresses/search/` — search by location and distance

## Example request body
```json
{
  "label": "Home",
  "street": "123 Main St",
  "city": "Bengaluru",
  "latitude": 12.9716,
  "longitude": 77.5946
}
```

## Search example
`GET /addresses/search/?latitude=12.9716&longitude=77.5946&distance_km=5`

## Important
- The application does not need a separate GUI.
- FastAPI's built-in Swagger UI and ReDoc documentation are sufficient.

## Public repository
- Option A: publish this project to a public repository (for example, GitHub) so reviewers can download all files.
- Example placeholder: `https://github.com/<your-username>/eastvantage-assignment`

## Notes
- The SQLite file `addresses.db` is created automatically on first run.
- The project uses only the libraries required by the assignment.
