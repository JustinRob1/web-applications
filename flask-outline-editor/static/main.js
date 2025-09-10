'use strict';

// From "Microsoft, Copilot "How can I create a proxy class to make calls to the outline API?", 2024-10-27
// From "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Proxy", 2024-10-27
class OutlineItem {
    constructor(url, text, children = []) {
        this.url = url;
        this.text = text;
        this.children = children;
    }

    // From Microsoft, Copilot "How can I create methods for GET, POST, PUT and DELETE requests using my Flask API?", 2024-10-27
    // From "https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch", 2024-10-27
    static async fetchItem(url) {
        // Sends a GET request to the Flask API to fetch the outline item at the given URL
        const response = await fetch(url);
        // Get the JSON data from the response
        const data = await response.json();
        // Create a new OutlineItem instance with the fetched data
        return new OutlineItem(data.url, data.text, data.children);
    }

    // Create a new child with the given text
    async addChild(text) {
        // Send our POST request body to the API endpoint
        const response = await fetch(this.url, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ text })
        });
        const data = await response.json();
        // Response body contains the JSON data we need to create a new child item
        const newChild = new OutlineItem(data.url, data.text, data.children);
        // Add the new child to the list of children for the parent item
        this.children.push(newChild);
        return newChild;
    }

    // Updates the text of the outline item
    async updateText(text) {
        // Send a PUT request to the API endpoint with the new text
        const response = await fetch(this.url, {
            method: 'PUT',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ text })
        });
        const data = await response.json();
        // Update the text on the page with the new text
        this.text = data.text;
    }

    // Simply send a DELETE request to the API endpoint at the item's URL
    async delete() {
        await fetch(this.url, { method: 'DELETE' });
    }
}

// From "https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/addEventListener", 2024-10-27
// From "https://developer.mozilla.org/en-US/docs/Web/API/Node/appendChild", 2024-10-27
// From "https://stackoverflow.com/questions/8682622/using-setinterval-to-do-simplistic-continuous-polling", 2024-10-28
// From Microsoft, Copilot "How can I use window.addEventListener('load', someFunction) to run a function once the page has loaded?", 2024-10-27
window.addEventListener('load', async function () {
    document.querySelector('h1').textContent = 'Outline';

    // Creates an instance of our proxy class, used to fetch the root outline item using the Flask API
    const root = await OutlineItem.fetchItem('/outline');
    // Need a container to hold the outline items
    const container = document.createElement('div');
    document.body.appendChild(container);

    // Maps each outline item URL to its corresponding DOM element
    // For example: {0: "outline/" -> <div ...}
    // Need to manipulate the proper element for polling updates
    const itemsMap = new Map();

    // Responsible for rendering all the outline items
    // Creates a div element for each item, creates buttons for edit, delete, and add
    // parentElement = container default to check for the root outline item
    // From Microsoft, Copilot "How can I render an outline item and its children for polling updates?", 2024-10-27
    function renderItem(item, parentElement = container) {
        // Get the DOM element for the item
        let itemElement = itemsMap.get(item.url);

        // Create a new element if it doesn't exist
        if (!itemElement) {
            // Store all the outline items in a div element
            itemElement = document.createElement('div');
            itemElement.className = 'outline-item';

            const textElement = document.createElement('span');
            // Set the text for the outline item
            textElement.textContent = item.text;
            itemElement.appendChild(textElement);

            // From Microsoft, Copilot "How can I create add, edit and delete buttons for each outline item?", 2024-10-27

            // Create an edit button for each outline item
            const editButton = document.createElement('button');
            editButton.textContent = 'Edit';
            editButton.addEventListener('click', () => {
                // From "https://developer.mozilla.org/en-US/docs/Web/API/Window/prompt", 2024-10-27
                const newText = prompt('Enter new text:', item.text);
                // Update the text of the outline item
                // PUT request to the API endpoint with the new text
                if (newText) {
                    item.updateText(newText).then(() => {
                        textElement.textContent = newText;
                    });
                }
            });
            // Add the edit button to the outline item
            itemElement.appendChild(editButton);

            // Create an add button for each outline item
            const addButton = document.createElement('button');
            addButton.textContent = 'Add Child';
            addButton.addEventListener('click', () => {
                const childText = prompt('Enter text for new child:');
                if (childText) {
                    // Add a new child to the parent item
                    // POST request to the API endpoint with the new child text
                    item.addChild(childText).then(newChild => {
                        // Recursively call the renderItem function to render the new child, creates a new div element
                        renderItem(newChild, itemElement);
                    });
                }
            });
            itemElement.appendChild(addButton);

            // Delete button does not appear for the root outline item
            if (parentElement !== container) {
                // Create a delete button for each outline item
                const deleteButton = document.createElement('button');
                deleteButton.textContent = 'Delete';
                deleteButton.className = 'delete-button';
                deleteButton.addEventListener('click', () => {
                    // When confirmed, delete the outline item and all of its children
                    item.delete().then(() => {
                        itemElement.remove();
                        // Remove the item from the map
                        itemsMap.delete(item.url);
                    });
                });
                itemElement.appendChild(deleteButton);
            }

            // Add the newly created element to the parent element
            parentElement.appendChild(itemElement);
            // Store the element in the map for future reference
            itemsMap.set(item.url, itemElement);
        }

        // We call GET request for the item, if the text doesn't match, update the text
        // Used for polling updates
        const textElement = itemElement.querySelector('span');
        if (textElement.textContent !== item.text) {
            textElement.textContent = item.text;
        }

        // Get the current children of the item element and store them in an array
        // Filter the array to only include elements with the class 'outline-item'
        const currentChildren = Array.from(itemElement.children).filter(el => el.classList.contains('outline-item'));

        // Create a set containing the URLs of the new children
        const newChildrenUrls = new Set(item.children);

        // Iterate over the current children and remove any that are not in the updated list of children
        currentChildren.forEach(childElement => {
            const childUrl = childElement.dataset.url;
            if (!newChildrenUrls.has(childUrl)) {
                // Remove the DOM element from the parent element
                childElement.remove();
                // Remove the item from the map
                itemsMap.delete(childUrl);
            }
        });

        // Recursively render all children of the outline
        // From Microsoft, Copilot "How can I display all of the outline items?", 2024-10-27
        item.children.forEach(childUrl => {
            OutlineItem.fetchItem(childUrl).then(childItem => renderItem(childItem, itemElement));
        });

        // Update the URL data attribute for the item element
        itemElement.dataset.url = item.url;
    }

    // Initial render of the root outline item
    renderItem(root);

    // Need to track the last time we polled for updates
    let lastPollTime = new Date().toISOString();

    // From Microsoft, Copilot "How can I add polling to get live updates?", 2024-10-27
    // Used to check if the outline data has had any updates
    async function pollUpdates() {
        // Make a GET request to the Flask API to get a list of updated items since the last poll time
        const response = await fetch(`/outline/updates?since=${lastPollTime}`);
        // Get the updated items from the response
        const updatedItems = await response.json();
        // Update the last poll time to the current time
        lastPollTime = new Date().toISOString();
    
        // For each updated item, render the lastest changes of the outline
        for (const update of updatedItems) {
            const item = await OutlineItem.fetchItem('/outline');
            renderItem(item);
        }
    }

    // Poll for updates every 2 seconds
    setInterval(pollUpdates, 2000);
});
