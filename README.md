# User Profile Card Generator

A simple form-based web application built with Python Flask, HTML and CSS.

## Features
- Collects a user's name, bio and image URL.
- Sends the form data to Flask using an HTTP POST request.
- Validates required fields and the image URL format.
- Displays a formatted profile card.

## Requirements
- Python 3.9 or newer
- pip

## Run locally

1. Extract this project folder.
2. Open a terminal in the project folder.
3. (Optional) Create and activate a virtual environment.
4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Start the Flask server:

   ```bash
   python app.py
   ```

6. Open this address in your browser:

   http://127.0.0.1:5000

## Project structure

```text
user_profile_card_generator/
├── app.py
├── requirements.txt
├── README.md
├── templates/
│   ├── index.html
│   └── profile.html
└── static/
    └── style.css
```

## How it works
The browser submits the form to `/profile` with the POST method. Flask reads
`name`, `bio`, and `image_url` from the submitted form, validates them, and
passes the profile data to `profile.html` for display.
