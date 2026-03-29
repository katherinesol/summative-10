# Expense Tracker API

A secure Flask REST API for tracking personal expenses with user authentication.

## Description

This API allows users to create accounts, log in, and manage their personal expenses. Each user can only access their own expenses. Features include:

- User registration and authentication (session-based)
- Secure password hashing with bcrypt
- Full CRUD operations for expenses
- Expense categories (Food, Transport, Entertainment, Shopping, Bills, Health, Other)
- Pagination support
- Protected routes

## Installation

1. Clone the repository
2. Navigate to the server directory
3. Install dependencies:

pipenv install
pipenv shell

4. Initialize and migrate the database:

flask db init
flask db migrate -m "initial migration"
flask db upgrade

5. Seed the database:

python3 seed.py

## Running the Application

python3 app.py

The server runs on http://localhost:5555

## API Endpoints

### Authentication

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /signup | Create new user account |
| POST | /login | Log in with username/password |
| DELETE | /logout | Log out current user |
| GET | /check_session | Check if user is logged in |

### Expenses (Protected - requires authentication)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /expenses | Get all expenses for current user (paginated) |
| POST | /expenses | Create a new expense |
| GET | /expenses/<id> | Get a specific expense |
| PATCH | /expenses/<id> | Update an expense |
| DELETE | /expenses/<id> | Delete an expense |

### Pagination

The /expenses endpoint supports pagination:

- page - Page number (default: 1)
- per_page - Items per page (default: 10)

Example: /expenses?page=2&per_page=5

### Expense Categories

Food, Transport, Entertainment, Shopping, Bills, Health, Other

## Test Credentials

- Username: katherine / Password: password123
- Username: testuser / Password: password123