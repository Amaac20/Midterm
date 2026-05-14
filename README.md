Secure Authentication API with FastAPI and SQLModel

Description:

Project developed with FastAPI and SQLModel to implement secure authentication using:

- Hashing with Bcrypt
- Automatic salting
- Pepper via environment variable
- SQLite database

Requirements
You must have the following installed:

- Python 3.13 or higher
- VS Code (optional)
- Git

The system allows:

- Registering users
- Logging in
- Securely storing passwords
- Implementing hashing with Bcrypt
- Applying automatic salting
- Integrating Pepper using environment variables

Technologies used:
- Python
- FastAPI
- SQLModel
- SQLite
- Passlib
- python-dotenv
- Uvicorn

Project structure

API_Midterm/
│── main.py
│── database.py
│── models.py
│── security.py

Step-by-step execution:
1. Clone the repository
git clone https://github.com/your-username/API_Midterm.git

Navigate to the folder:
cd API_Midterm

2. Create a virtual environment
python -m venv venv

3. Activate the virtual environment
In PowerShell:

venv\Scripts\activate
4.Run the API
Run:
uvicorn main:app --reload
Open the documentation

Go to your browser:
http://127.0.0.1:8000/docs
│── .env
│── users.db
│── README.md
