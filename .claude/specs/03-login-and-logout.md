# Spec: Login and Logout

## Overview

Implement login and logout functionality so registered users can authenticate and maintain a session. The login form already exists in `login.html` — this step wires up the POST handler with credential verification using werkzeug's password hashing, stores the user in Flask's session, and provides a logout route that clears the session. The navbar updates dynamically to show the logged-in user's name and a logout link instead of "Sign in / Get started".

## Depends on

- Step 01 (Database Setup) — requires the `users` table and `get_db()` helper.
- Step 02 (Registration) — users must exist in the database to log in.

## Routes

- `POST /login` — validates credentials, sets session, redirects to dashboard (or landing for now) — public
- `GET /logout` — clears session, redirects to landing — logged-in only

## Database changes

No database changes — the `users` table already has all required fields (`id`, `name`, `email`, `password_hash`).

## Templates

- **Modify:** `templates/base.html` — conditionally show logged-in nav (user name + logout link) vs public nav (sign in + get started)
- **Modify:** `templates/login.html` — preserve email value on failed login attempt

## Files to change

- `app.py` — update `/login` route to handle POST, implement `/logout` route, add `session` import
- `database/db.py` — add `get_user_by_email(email)` helper function
- `templates/base.html` — conditional navbar based on session state
- `templates/login.html` — preserve email input value on error

## Files to create

None.

## New dependencies

No new dependencies — `werkzeug.security.check_password_hash` and Flask's `session` are already available.

## Rules for implementation

- No SQLAlchemy or ORMs
- Parameterised queries only — never use f-strings or string formatting in SQL
- Passwords verified with `werkzeug.security.check_password_hash()`
- Use CSS variables — never hardcode hex values
- All templates extend `base.html`
- Store only `user_id` and `user_name` in the Flask session — never store the password hash
- On invalid credentials, show a generic error ("Invalid email or password") — do not reveal whether the email exists
- On login failure, preserve the entered email in the form
- On successful login, redirect to `/` (landing page for now — dashboard comes in a later step)
- Logout must clear the entire session and redirect to `/`
- The navbar in `base.html` must check `session.get('user_id')` to decide which nav links to show
- Logged-in nav shows: user's name and a "Sign out" link
- Public nav shows: "Sign in" and "Get started" (current behavior)

## Definition of done

- [ ] `POST /login` with valid email and password sets the session and redirects to `/`
- [ ] `POST /login` with wrong password shows "Invalid email or password" error
- [ ] `POST /login` with non-existent email shows the same generic error
- [ ] Email value is preserved in the form after a failed login attempt
- [ ] After login, navbar shows user's name and "Sign out" link
- [ ] After login, navbar hides "Sign in" and "Get started" links
- [ ] `GET /logout` clears the session and redirects to `/`
- [ ] After logout, navbar reverts to public state (Sign in / Get started)
- [ ] Flash message from registration still appears correctly on the login page
- [ ] App starts and runs without errors on port 5001
- [ ] Existing seed data and demo user (demo@spendly.com / demo123) can log in successfully
