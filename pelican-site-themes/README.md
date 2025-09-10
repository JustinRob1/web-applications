# Pelican Static Site with Custom Themes

This project is a static website generated using [Pelican](https://getpelican.com/), a Python-based static site generator. The site demonstrates the use of custom themes, static assets, and content organization.

## Purpose

The purpose of this project is to:
- Learn how to create and apply custom themes and styles
- Organize and publish static content, including HTML and Markdown articles
- Experiment with site configuration, theming, and deployment workflows

## Summary

- Content is stored in the [`content/`](content/) directory, including HTML and Markdown files for articles and literary works.
- Custom themes and styles are located in [`templates/mytheme/static/`](templates/mytheme/static/), with templates in [`templates/mytheme/templates/`](templates/mytheme/templates/).
- Site configuration is managed in [`pelicanconf.py`](pelicanconf.py) and [`publishconf.py`](publishconf.py).
- Build and deployment tasks are defined in the [`Makefile`](Makefile) and [`tasks.py`](tasks.py).

## Assumptions

- No dynamic server-side code is used; all content is statically generated.
- The site is designed for single-author or small-scale publishing.

## How to Run

1. **Install dependencies**  
   Make sure you have Python 3 and Pelican installed:
   ```sh
   pip install pelican
   ```

2. **Build the site**  
   Generate the static site output:
   ```sh
   make html
   ```

3. **Serve locally**  
   Start a local server to preview the site:
   ```sh
   make serve
   ```
   Then open [http://localhost:8000/](http://localhost:8000/) in your browser.

4. **Publish**  
   To generate the production version:
   ```sh
   make publish
   ```

## Citations

* [https://developer.mozilla.org/en-US/](https://developer.mozilla.org/en-US/)
* [https://getpelican.com/](https://getpelican.com/)