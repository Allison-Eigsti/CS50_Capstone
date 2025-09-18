let currentFeed = 'personal'

document.addEventListener('DOMContentLoaded', function() {
    const personalFeed = document.querySelector('#my-feed');
    if (personalFeed) load_entries(personalFeed, 'personal');

    const communityFeed = document.querySelector('#community-feed');
    if (communityFeed) load_entries(communityFeed, 'community');
});

function load_entries(container, feedType) {
    container.innerHTML = '';

    fetch(`/journal/entries?feed=${feedType}`)
    .then(response => response.json())
    .then(data => {
        if (!data.entries || data.entries.length === 0) {
            container.innerHTML = `<h3>No entries found.</h3>`;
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

            container.appendChild(element);
        });
    })
}