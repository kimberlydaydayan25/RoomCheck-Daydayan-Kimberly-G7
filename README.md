# RoomCheck

RoomCheck is a Django web application for checking and managing classroom availability and class schedules. It is built for students and instructors of the school.

## Tech Stack

- Python / Django (full stack, Django templates)
- PostgreSQL via Supabase
- python-dotenv for environment variables

## User Roles

- **Student:** logs in to the student dashboard, can view and search class schedules, can view the list of rooms, and can view and edit their own profile.
- **Instructor:** logs in to the instructor dashboard, can add, edit, and delete rooms, can add, edit, and delete their own class schedules, and can view and edit their own profile.

Each role can only open its own dashboard. Typing the other role's URL redirects the user back to their own dashboard.

## Features (Project Development 1: Account Feature)

- Account registration with input validation (ID number format, unique email, password confirmation)
- Login and logout using Django's built-in authentication (hashed passwords)
- Role-based dashboards (Student and Instructor)
- User profile: view and update your own name, email, and contact number

## Core Feature (Project Development 2): Class Schedule and Room Management

Instructors manage classrooms and class schedules, and students look up which class is in a room and when.

- **Room management (instructor):** add, edit, and delete rooms (name, building, capacity). Room names must be unique. A room that still has schedules cannot be deleted.
- **Class schedule management (instructor):** add, edit, and delete class schedules (room, course code, subject, day, start time, end time).
- **Ownership:** an instructor can only edit or delete their own schedules. The instructor is set automatically from the logged-in account.
- **View and search (students and instructors):** view all schedules and rooms. Search schedules by room, course code, or subject.
- **Validation:**
  - Course code must look like `IT 301`.
  - End time must be after start time.
  - A room cannot be double-booked: schedules that overlap in the same room on the same day are rejected.
  - Room name must be unique and capacity must be at least 1.
- **Messages:** success and error messages are shown after each action.
- **Access control:** all pages require login. Only instructors can add, edit, or delete. Students have read-only access.

### Main Pages

| Page | URL | Access |
| --- | --- | --- |
| Class schedules | `/schedules/` | Students, Instructors |
| Add / edit / delete schedule | `/schedules/add/`, `/schedules/<id>/edit/`, `/schedules/<id>/delete/` | Instructors |
| Rooms | `/rooms/` | Students, Instructors |
| Add / edit / delete room | `/rooms/add/`, `/rooms/<id>/edit/`, `/rooms/<id>/delete/` | Instructors |

## Deployment

- **Live application:** [RoomCheck on Render](https://roomcheck-daydayan-kimberly-g7.onrender.com)
- **Final SRS:** [RoomCheck Final SRS](docs/RoomCheck-Daydayan-Kimberly-G7-SRS.pdf)
- **Hosting:** Render web service deployed from the main branch.
- **Database:** Hosted PostgreSQL through Supabase.
- **Static files:** Collected during the Render build and served with WhiteNoise.
- **Production settings:** SECRET_KEY, DEBUG=False, and DATABASE_URL are configured in Render environment settings. Production secrets are not stored in this repository.

### Deployment steps

1. Merge the reviewed release changes into main; the Render Blueprint deploys that branch.
2. In Render, provide the Supabase PostgreSQL connection string as DATABASE_URL; let Render generate SECRET_KEY and set DEBUG to False.
3. Render installs packages from requirements.txt, runs collectstatic --no-input, and applies database migrations.
4. Render starts the application with gunicorn config.wsgi:application.
5. Open the public HTTPS deployment and verify the role accounts, room and schedule pages, and custom error handling.

## Test Accounts (demonstration only)

Use these accounts only for evaluation. Passwords are test passwords, not personal passwords.


| Role | ID number | Password |
| --- | --- | --- |
| Student | 16-0837-450 | RoomCheck |
| Instructor | 16-0000-001 | CheckRoom |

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


## Running Tests

Run the automated tests with the isolated test settings:

```bash
python manage.py test --settings=config.test_settings
```