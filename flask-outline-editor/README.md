# Flask Outline Editor

This project is a web-based outline editor built with Flask. It allows users to create, edit, and organize hierarchical outline items (similar to a tree structure) through a RESTful API and a dynamic JavaScript frontend.

## Summary

The application demonstrates:
- Flask application structure and routing
- Serving static files and HTML templates
- RESTful API for outline item CRUD operations
- Real-time frontend updates using JavaScript and fetch API
- Dynamic rendering and manipulation of nested outline items

The backend is implemented in [`outliner.py`](outliner.py), which handles API endpoints and serves static assets. The frontend is provided in [`templates/ui.html`](templates/ui.html) and enhanced with JavaScript in [`static/main.js`](static/main.js) and styled with [`static/style.css`](static/style.css).

## Assumptions

- No user authentication is implemented; all users can edit the outline.
- Outline data is stored in memory and will be lost when the server restarts.
- The application is single-user and not designed for concurrent editing.

## How to Run

1. **Install dependencies**  
   Make sure you have Python 3 and Flask installed.  
   You can install Flask with:
   ```sh
   pip install flask
   ```

2. **Run the server**  
   In the project directory, start the Flask app:
   ```sh
   python outliner.py
   ```

3. **Access the application**  
   Open your browser and go to [http://localhost:5000/](http://localhost:5000/)

## Citations

* [https://developer.mozilla.org/en-US/](https://developer.mozilla.org/en-US/)
* [https://www.moesif.com/blog/technical/api-development/Building-RESTful-API-with-Flask/](https://www.moesif.com/blog/technical/api-development/Building-RESTful-API-with-Flask/)