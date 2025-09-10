# Django Polls App with Heroku Deployment

This project is a web-based polling application built with Django and designed for deployment on Heroku. Users can view polls, vote on choices, and add comments to polls. The app demonstrates Django fundamentals, REST API integration, and deployment to a cloud platform.

## Summary

The application demonstrates:
- Django project and app structure
- CRUD operations for polls, choices, and comments
- REST API endpoints using Django REST Framework (see [`polls/serializers.py`](polls/serializers.py))
- Markdown rendering for comments using JavaScript ([`webapp/markdown-renderer.js`](webapp/markdown-renderer.js))
- Deployment configuration for Heroku (see [`Procfile`](Procfile) and [`requirements.txt`](requirements.txt))
- Use of Django templates and static files

The backend is implemented in the [`polls`](polls/) app, with views and API endpoints in [`polls/views.py`](polls/views.py). The frontend uses templates in [`polls/templates/polls/`](polls/templates/polls/) and static JavaScript for Markdown rendering.

## Assumptions

- User authentication is not implemented; all users can vote and comment.
- The database is configured for SQLite by default, but Heroku uses PostgreSQL in production.
- Comments support Markdown formatting.

## How to Run

1. **Install dependencies**  
   Make sure you have Python 3 and pip installed.  
   Install the required packages:
   ```sh
   pip install -r requirements.txt
   ```

2. **Apply migrations**  
   Run the following command to set up the database:
   ```sh
   python manage.py migrate
   ```

3. **Run the development server**  
   Start the server with:
   ```sh
   python manage.py runserver
   ```

4. **Access the application**  
   Open your browser and go to [http://localhost:8000/](http://localhost:8000/)

5. **Deploy to Heroku**  
   - Make sure you have the [Heroku CLI](https://devcenter.heroku.com/articles/heroku-cli) installed.
   - Log in and create a new Heroku app.
   - Push your code and run migrations on Heroku:
     ```sh
     heroku create
     git push heroku main
     heroku run python manage.py migrate
     heroku open
     ```