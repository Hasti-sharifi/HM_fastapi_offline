# Music Album Management API

A simple REST API built with **Python**, **FastAPI Offline**, and **SQLite** for managing music album information.

This project allows users to create, retrieve, update, and delete albums through API endpoints. Each album contains its name, artist, number of tracks, and cover image URL.

## Features

- Get all albums
- Find an album by its ID
- Search for an album by name
- Get albums by artist
- Add a new album
- Update an existing album
- Delete an album
- Store album information locally using SQLite

## Technologies Used

- Python
- FastAPI Offline
- SQLite3
- Requests

## Project Structure

```text
HM_fastapi_offline/
│
├── SRC/
│   ├── app.py          # API routes and application
│   ├── music_db.py     # SQLite database operations
│   └── request.py      # Functions for sending HTTP requests
│
├── Album.db            # SQLite database (created automatically if needed)
├── requirements.txt    # Project dependencies
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/your-repository-name.git
```

### 2. Navigate to the project folder

```bash
cd HM_fastapi_offline
```

### 3. Create a virtual environment (recommended)

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

On macOS or Linux:

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## Run the Application

Start the API from the project root directory:

```bash
uvicorn SRC.app:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

The SQLite database and `albums` table are initialized by the database module when the application imports it. If the database file does not exist, SQLite creates it.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/getall` | Get all albums |
| GET | `/get-album/{id}` | Get an album by ID |
| GET | `/get-album-name/{name}` | Get an album by name |
| GET | `/get-album-by-artist/{artist}` | Get albums by artist |
| POST | `/add-album` | Add a new album |
| PUT | `/update-album` | Update an existing album |
| DELETE | `/delete-album/{id}` | Delete an album by ID |

### Add an Album

Send a `POST` request to:

```text
/add-album
```

Required query parameters:

- `name` — Album name
- `artist` — Artist name
- `musics` — Number of tracks
- `cover` — Album cover URL

Example:

```text
http://127.0.0.1:8000/add-album?name=Ruby&artist=Jennie&musics=15&cover=https://example.com/cover.jpg
```

### Update an Album

Send a `PUT` request to:

```text
/update-album
```

Required query parameters:

- `id` — Album ID
- `name` — Album name
- `artist` — Artist name
- `musics` — Number of tracks
- `cover` — Album cover URL

### Delete an Album

Send a `DELETE` request to:

```text
/delete-album/{id}
```

Replace `{id}` with the ID of the album you want to delete.

## Database Structure

The project uses an SQLite database named `Album.db`.

The `albums` table contains the following columns:

| Column | Type | Description |
|---|---|---|
| `id` | INTEGER | Primary key, auto-incremented |
| `name` | TEXT | Album name |
| `artist` | TEXT | Artist name |
| `musics` | INTEGER | Number of tracks |
| `cover` | TEXT | Album cover URL |

## Notes

- The API uses SQLite, so no separate database server is required.
- Album cover images are stored as URLs, not as image files.
- The `request.py` module contains helper functions for making HTTP requests to the API.

## License

This project was created for educational and practice purposes.
