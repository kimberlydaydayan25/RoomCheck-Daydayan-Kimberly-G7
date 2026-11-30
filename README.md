# RoomCheck

RoomCheck is a Django web application for checking and managing classroom availability and class schedules. It is built for students and instructors of the school.

## Tech Stack

- Python / Django (full stack, Django templates)
- PostgreSQL via Supabase
- python-dotenv for environment variables

## User Roles

- **Student:** logs in to the student dashboard and can view and edit their own profile.
- **Instructor:** logs in to the instructor dashboard and can view and edit their own profile.

Each role can only open its own dashboard. Typing the other role's URL redirects the user back to their own dashboard.

## Features (Project Development 1: Account Feature)

- Account registration with input validation (ID number format, unique email, password confirmation)
- Login and logout using Django's built-in authentication (hashed passwords)
- Role-based dashboards (Student and Instructor)
- User profile: view and update your own name, email, and contact number

## Core Feature (Project Development 2)

Coming in Project Development 2.

## Setup Steps

1. Clone the repository:

   ```
   git clone https://github.com/kimberlydaydayan25/RoomCheck-Daydayan-Kimberly-G7.git
   ```

2. Go into the project folder:

   ```
   cd RoomCheck-Daydayan-Kimberly-G7
   ```

3. Create a virtual environment:

   ```
   python -m venv venv
   ```

4. Activate it (Windows):

   ```
   venv\Scripts\activate
   ```

5. Install the requirements:

   ```
   pip install -r requirements.txt
   ```

6. Copy `.env.example` to `.env` and fill in your own values:

   ```
   SECRET_KEY=your-secret-key-here
   DEBUG=True
   DATABASE_URL=postgresql://USER:PASSWORD@HOST:5432/postgres
   ```

7. Run the migrations:

   ```
   python manage.py migrate
   ```

8. Start the development server:

   ```
   python manage.py runserver
   ```

9. Open http://127.0.0.1:8000/ in your browser.

## Notes

- The `.env` file is not committed to the repository. Never share your database password or secret key.
- The project uses Supabase (PostgreSQL), not SQLite.