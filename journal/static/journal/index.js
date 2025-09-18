document.addEventListener('DOMContentLoaded', function() {
    const myFeed = document.querySelector('#my-feed');
    if (myFeed) {
        load_posts();
    }
    
});

function load_posts() {
    const myFeed = document.querySelector('#my-feed');
    myFeed.innerHTML = '';

    fetch(`/journal/entries/`)
    .then(response => response.json())
    .then(data => {
        if (!data.entries || data.entries.length === 0) {
            myFeed.innerHTML = `<h3>No entries found.</h3>`;
            return;
        }

        data.entries.forEach(entry => {
            const element = document.createElement('section');
            element.className = 'entry-container';

            const updatedDate = new Date(entry.updated_at).toLocaleString();
            const createdDate = new Date(entry.created_at).toLocaleString();

            element.innerHTML = 
            `<h3>${entry.title}</h3>
            <p class="body-preview">${entry.body.slice(0, 200)}${entry.body.length > 200 ? '...' : ''}</p>
            <p>${new Date(entry.updated_at) > new Date(entry.created_at) ? `Last edited: ${updatedDate}` : `Published: ${createdDate}`}</p>`;

            myFeed.appendChild(element);
        });
    })
}