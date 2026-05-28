# Spec: Registration

## Overview
Implement user registration so new users can create an account for Spendly.

## Depends on
- 01-database-setup

## Assumptions
- The `users` table already exists.
- The table contains at least: `id`, `name`, `email`, `password_hash`.
- `email` is unique.
- This app uses Flask with direct SQL access, not an ORM.

## Routes
- GET `/register` — render registration page — public
- POST `/register` — validate form input, create user, redirect on success — public

## Database changes
- No schema changes required.

## Templates
- Modify `templates/register.html`
  - Form fields: `name`, `email`, `password`
  - Show validation errors
  - Preserve submitted `name` and `email` values when validation fails
  - Extend `base.html`
  - Use CSS variables only; no hardcoded hex values

## Files to change
- `app.py`
  - Add POST handler for `/register`
  - Read values via `request.form.get(...)`
  - Trim `name` and `email`
  - Validate required fields
  - Check whether email already exists using a parameterized query
  - Hash password with `werkzeug.security.generate_password_hash`
  - Insert user with a parameterized query
  - Redirect to `/login` after successful registration

## Files to create
- None

## New dependencies
- None

## Rules for implementation
- No SQLAlchemy or ORMs
- Parameterized queries only
- Passwords must be hashed with Werkzeug
- Do not store plaintext passwords
- All templates must extend `base.html`
- Use CSS variables; never hardcode hex values

## Definition of done
- [ ] User can submit `name`, `email`, and `password` from `/register`
- [ ] Missing required fields prevent insert and show validation errors
- [ ] Duplicate email prevents insert and shows an error
- [ ] Successful registration inserts a new row into `users`
- [ ] Stored password uses `generate_password_hash`
- [ ] Successful registration redirects to `/login`
- [ ] `templates/register.html` extends `base.html` and uses CSS variables only
