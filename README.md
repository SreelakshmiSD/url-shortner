# URL Shortener

A minimal Django-based URL shortener with a clean Bootstrap interface.

## Features

- ✅ Shorten long URLs with 6-character codes
- ✅ Redirect shortened links to original URLs  
- ✅ Clean, responsive Bootstrap UI
- ✅ Copy-to-clipboard functionality
- ✅ Docker support for one-command deployment

## Quick Start

### Option 1: Docker (Recommended)
```bash
docker-compose up --build
```

### Option 2: Local Development
```bash
pip install -r requirements.txt
python3 manage.py migrate
python3 manage.py runserver
```

Visit `http://127.0.0.1:8000` to use the URL shortener.

## Usage

1. Enter a long URL in the input field
2. Click "Shorten" to generate a short link
3. Copy and share the shortened URL
4. Shortened URLs redirect to the original destination

## API

- `POST /shorten/` - Create shortened URL
- `GET /<short_code>/` - Redirect to original URL

## Tech Stack

- **Backend**: Django 4.2
- **Frontend**: HTML5, CSS3, Bootstrap 5
- **Database**: SQLite (in-memory for development)
- **Deployment**: Docker