# Flask & MongoDB — DevOps Assignment 3

A small Flask application with:

1. **Task 1 — JSON API route:** `GET /api` reads a backend file (`data.json`) and returns its content as a JSON list.
2. **Task 2 — Frontend form + MongoDB Atlas:** a form at `GET /` inserts the submitted data into a MongoDB Atlas collection.
   - On success the user is redirected to `/success`, showing **"Data submitted successfully"**.
   - On error (missing fields or a database problem) the error is shown on the same form page, with no redirect.

## Project structure

```
Flask_and_MongoDB_PrakharJain/
├── app.py                  # Flask application (routes + MongoDB insert)
├── data.json               # Backend file read by /api
├── requirements.txt
├── .env.example            # Template for environment variables (copy to .env)
├── .gitignore
├── templates/
│   ├── index.html          # Registration form + error message
│   └── success.html        # "Data submitted successfully" page
├── static/style.css
└── docs/
    ├── Assignment_3_Flask_and_MongoDB_Documentation.docx
    └── screenshots/        # Evidence screenshots used in the documentation
```

## Setup

1. Create a virtual environment and install dependencies:

   ```bash
   python3 -m venv venv
   source venv/bin/activate        # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. Create a free cluster on MongoDB Atlas, add a database user and allow your IP.

3. Copy `.env.example` to `.env` and paste your own Atlas connection string:

   ```
   MONGODB_URI=mongodb+srv://<username>:<password>@<cluster>.mongodb.net/?retryWrites=true&w=majority
   MONGODB_DB=devops_assignment
   MONGODB_COLLECTION=submissions
   ```

   `.env` is listed in `.gitignore` and must never be committed or shared.

4. Run the app:

   ```bash
   python app.py
   ```

   Open http://127.0.0.1:5000/ for the form and http://127.0.0.1:5000/api for the JSON API.

## Try it

- API: `curl http://127.0.0.1:5000/api`
- Form: fill http://127.0.0.1:5000/ and submit.
- Error handling: stop the database / use a wrong `MONGODB_URI`, submit again — the error appears on the same page.

## Documentation

Full write-up with commands, screenshots and explanations:
`docs/Assignment_3_Flask_and_MongoDB_Documentation.docx`
