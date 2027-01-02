# Notes Board Plan

## Goal
Build a Notes Board using Flask and JavaScript.

## API Endpoints

| Method | Endpoint | Description | Status Code |
|---|---|---|---|
| GET | /api/notes | Get all notes as JSON | 200 |
| POST | /api/notes | Add a note | 201 |
| DELETE | /api/notes/<id> | Delete a note | 204 |
| DELETE | /api/notes/<id> | Note not found | 404 |

## Server
- Use Python and Flask.
- Store notes in a Python list.
- Give each note a unique ID.

## Client
- Flask serves index.html at /.
- Use fetch() to communicate with the API.
- Show notes when the page loads.
- Add notes using a text box.
- Delete notes using an X button.
- Do not reload the page.

## Tests
- GET returns an empty list initially.
- POST returns 201.
- DELETE removes a note and returns 204.
- DELETE missing note returns 404.

## Completion
- Run pytest.
- Test the website.
- Capture a Network screenshot.
- Open a GitHub PR.