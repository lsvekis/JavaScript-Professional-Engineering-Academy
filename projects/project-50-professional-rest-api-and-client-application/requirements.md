# Professional REST API and Client Application: requirements

## Problem

Real applications are two programs that must agree: a server that protects data and a client that people use. The server must refuse requests without a valid token (401), refuse actions a role may not take (403), reject bad data with field messages (422) and never leak internal errors (500). The client must show each of those in the right place instead of failing silently.

## User stories

- As a team member, I want to see and add projects.
- As an admin, I want only admins to delete projects.
- As an operator, I want a log of who did what, and no internal details leaked to clients.

## Functional requirements

1. compose(middleware) runs functions (ctx, next) in order; each can answer or call next().
2. authenticate reads 'Authorization: Bearer <token>'; unknown or missing tokens get 401 with WWW-Authenticate: Bearer.
3. Roles: viewer reads, editor creates and updates, admin also deletes; a forbidden action is 403 'Your role (viewer) cannot do this.'
4. Projects need a name of 3–80 characters and a status of active, paused or done.
5. Routes: GET /api/health (public), GET /api/me, GET/POST /api/projects (?status=), PATCH/DELETE /api/projects/:id; 404, 405 with Allow, 400 for bad JSON.
6. Every request is logged as method, path, status and user; a thrown error becomes 500 with a generic message and is logged.
7. The client shows who is signed in, the filtered list, field errors next to the form and permission errors in an alert.

## Acceptance criteria

- [ ] Signed in as Cy (viewer), creating a project shows 'Your role (viewer) cannot do this.'
- [ ] As Ben (editor), the name 'Go' shows 'Name must be 3–80 characters.' next to the field.
- [ ] As Ada (admin), deleting project 3 logs 'DELETE /api/projects/3 → 204 (Ada Park)'.
- [ ] Without a token the page says 'Not signed in.'
