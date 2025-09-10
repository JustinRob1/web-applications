from flask import Flask, Response, request, jsonify, abort
from datetime import datetime

app = Flask(__name__)

# Need to track the changes made to the outline
changes = []

# Helper function to record the changes made to the outline, includes the URL and timestamp
def record_change(url):
    changes.append({'url': url, 'timestamp': datetime.utcnow()})

# From Microsoft, Copilot "How can I serve my static files at their given paths?", 2024-10-27
# Need to read the file content of the static files in order to return them as responses
def read_file(filepath):
    with open(filepath, 'rb') as f:
        return f.read()

# From "https://flask.palletsprojects.com/en/latest/quickstart/", 2024-10-27
# From "https://www.geeksforgeeks.org/use-jsonify-instead-of-json-dumps-in-flask/", 2024-10-27
# Response function from "https://uofa-cmput404.github.io/labsignments/flask.html", 2024-10-27

# Each static file is served at its given path as per the requirements
@app.route('/')
def serve_index():
    content = read_file('templates/ui.html')
    return Response(content, mimetype='text/html')

@app.route('/style.css')
def serve_css():
    content = read_file('static/style.css')
    return Response(content, mimetype='text/css')

@app.route('/main.js')
def serve_javascript():
    content = read_file('static/main.js')
    return Response(content, mimetype='application/javascript')

@app.route('/favicon.ico')
def serve_favicon():
    content = read_file('static/favicon.ico')
    return Response(content, mimetype='image/x-icon')

# From "https://stackoverflow.com/questions/2482602/a-general-tree-implementation", 2024-10-27
class OutlineItem:
    # Each node needs to store some text and sub-items
    # Structure remembers whcih items go inside of other nodes and the order of the items
    def __init__(self, text):
        self.text = text
        self.children = []

    def add_child(self, child):
        self.children.append(child)

    # From "https://www.codecademy.com/learn/learn-data-structures-and-algorithms-with-python/modules/trees/cheatsheet", 2024-10-27
    # Need to reset the indices of the children after removing a child
    def remove_child(self, child):
        self.children.remove(child)
        
    def get_children(self):
        return self.children

    # From Microsoft, Copilot "How can I create the proper JSON representation of the outline items? Each child item should
    # only have its url", 2024-10-27
    # Returns the JSON representation of the current node as per the requirements
    # url_prefix is the path to the current node
    def to_dict(self, url_prefix=''):
        # Remove trailing slashes from the URL as per the requirements
        url_prefix = url_prefix.rstrip('/')
        return {
            'url': f'{url_prefix}',
            'text': self.text,
            # Adds the URLs for each child item of the current node
            'children': [f'{url_prefix}/{i}' for i in range(len(self.children))]
        }
        
root = OutlineItem("Root")

# From Microsoft, Copilot "How can I find the outline item at a given path?", 2024-10-27
def get_item(path):
    if path == '':
        return root
    # Get the index of each child item in the path
    parts = path.strip('/').split('/')
    # We start at the root node
    current_item = root
    # Traverse the path from the root node to the desired node in the outline
    for part in parts:
        # At each level, we get the child item at the index specified in the path
        try:
            index = int(part)
            current_item = current_item.children[index]
        # If the index is invalid, we return a 404 error
        # From "https://flask.palletsprojects.com/en/stable/api/#flask.abort", 2024-10-27
        except (ValueError, IndexError):
            abort(404)
    # Returns the outline item object
    return current_item

# API endpoints with help from "https://www.moesif.com/blog/technical/api-development/Building-RESTful-API-with-Flask/", 2024-10-27
# From "https://towardsdatascience.com/creating-restful-apis-using-flask-and-python-655bad51b24", 2024-10-27

@app.route('/outline/', methods=['GET'])
def get_root():
    # Returns JSON representation of the root node
    return jsonify(root.to_dict('/outline'))

@app.route('/outline/<path:path>', methods=['GET'])
def get_outline(path):
    # Simply returns the JSON representation of the outline item at the given path
    # Path just represents the indices of the items to the desired node (e.g., 0/1/2)
    item = get_item(path)
    return jsonify(item.to_dict(f'/outline/{path}'))

# From Microsoft, Copilot "How can I send POST requests to the root node of the outline?", 2024-10-27
@app.route('/outline/', defaults={'path': ''}, methods=['POST'])
@app.route('/outline/<path:path>', methods=['POST'])
def create_item(path):
    # Find the parent node of the child item to be added
    parent_item = get_item(path)
    # Create a new child item with the text provided in the request
    # Request only needs to contain the text of the new item
    # Default is non if no text is provided
    child_item = OutlineItem(request.json.get('text', ''))
    parent_item.add_child(child_item)
    # Add to root node
    if path == '':
        child_url = f'/outline/{len(root.children) - 1}'
    # Add to the specified parent node
    else:
        # URL path index will be the end of the parent node's children list
        child_url = f'/outline/{path}/{len(parent_item.children) - 1}'
    record_change(child_url)
    # Return the JSON representation of the new child item as per the requirements
    return jsonify(child_item.to_dict(child_url)), 201

@app.route('/outline/', defaults={'path': ''}, methods=['PUT'])
@app.route('/outline/<path:path>', methods=['PUT'])
def update_outline_item(path):
    # Get the outline item from the given path and update its text to the text provided in the request
    item = get_item(path)
    item.text = request.json.get('text', item.text)
    record_change(f'/outline/{path}')
    return jsonify(item.to_dict(f'/outline/{path}')), 200

# From Microsoft, Copilot "How can I send DELETE requests to specified items?", 2024-10-27
# Cannot delete the root node
@app.route('/outline/<path:path>', methods=['DELETE'])
def delete_outline_item(path):
    # Get the indices of each child item in the path
    parts = path.strip('/').split('/')
    # We are deleting a direct child of the root node
    if len(parts) == 1:
        index = int(parts[0])
        root.children.pop(index)
    # Need to traverse the path from the root node to the parent node of the item to be deleted
    else:
        # Get the path of the parent of the node we want to delete, it is everything except the index of the node to be deleted
        parent_path = '/'.join(parts[:-1])
        # Get the outline item object of the parent node
        parent_item = get_item(parent_path)
        index = int(parts[-1])
        # Remove the child item at the specified index from the parent node
        parent_item.children.pop(index)
    record_change(f'/outline/{path}')
    return '', 204

# API endpoint used to get the updates made to the outline
@app.route('/outline/updates', methods=['GET'])
def get_updates():
    # Get the timestamp of the last update from the request
    since = request.args.get('since')
    # If there have been changes, then return the outline items that have been updated since the last update
    if since:
        since = datetime.fromisoformat(since).replace(tzinfo=None) 
        # Get a list of items that have been updated since the last update 
        updated_items = [change for change in changes if change['timestamp'] > since]
    # Otherwise, return the empty changes list
    else:
        updated_items = changes
    return jsonify(updated_items)

if __name__ == '__main__':
    app.run(debug=True)