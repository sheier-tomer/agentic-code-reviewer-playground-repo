# Dummy Auth API

A simple authentication API built with FastAPI for testing code review tools.

## Setup

1. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables:
```bash
export DATABASE_URL="postgresql+asyncpg://user:pass@localhost/db"
```

4. Run the server:
```bash
uvicorn src.main:app --reload
```

## API Endpoints

- `POST /auth/register` - Register a new user
- `POST /auth/login` - Login and get a token
- `GET /users/` - List all users
- `GET /users/{id}` - Get a specific user
- `POST /users/` - Create a user
- `PUT /users/{id}` - Update a user
- `DELETE /users/{id}` - Delete a user
- `GET /users/search?q=` - Search users
