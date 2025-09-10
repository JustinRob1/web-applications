# Django Markdown Editor

This project is a simple web-based Markdown editor built with Django. It allows users to create, edit, and view wiki-style pages with Markdown formatting, and includes features such as emoji support and a like system for pages.

## Summary

The application demonstrates the following concepts:
- Django project and app structure
- Basic CRUD operations for wiki pages
- Markdown rendering in templates
- Emoji insertion in the editor
- Like functionality for pages
- Use of Django templates and static files (JavaScript for editor enhancements)

The code is organized into a Django project (`lab2`) with a single app (`wiki`). The frontend uses custom JavaScript for Markdown editing and emoji support, located in the `webapp/` directory.

## Assumptions

- The application is intended for local development and demonstration purposes.
- User authentication is not implemented; all users can edit and like pages.
- The database used is SQLite by default (as configured in Django's settings).
- The like system is basic and does not prevent multiple likes from the same user.

## How to Run

1. **Install dependencies**  
   Make sure you have Python 3 and pip installed.  
   Install the required packages:
   ```sh
   pip install -r requirements.txt
    ``` 

2. **Apply Migrations**  
   Navigate to the lab2/ directory and run:
   ```sh
   python manage.py migrate
   ```

3. **Run the Development Server**
   Still in the lab2/ directory, start the server:
   ```sh
   python manage.py runserver
   ```

4. **Access the Application**
    Open your browser and go to http://localhost:8000/

## Citations

* [https://docs.djangoproject.com/en/5.1/](https://docs.djangoproject.com/en/5.1/)
* [https://docs.djangoproject.com/en/5.1/intro/tutorial01/](https://docs.djangoproject.com/en/5.1/intro/tutorial01/)
* [https://github.com/UAlberta-CMPUT401-Wi2024/api-assignment-JustinRob1](https://github.com/UAlberta-CMPUT401-Wi2024/api-assignment-JustinRob1) 
* 