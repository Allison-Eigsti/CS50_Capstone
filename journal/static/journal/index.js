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
            element.dataset.id = entry.id;
            const authorInfo = feedType === 'community' ? `<p>Author: ${entry.user}</p>
            ${entry.is_owner ? `<button class='btn' id='btn-edit'>Edit</button>` : ''}` : '';

            element.innerHTML = 
            `<h3>${entry.title}</h3>
            <div>${authorInfo}</div>
            <p class="body-preview">${entry.body.slice(0, 200)}${entry.body.length > 200 ? '...' : ''}</p>
            <p>${entry.updated_at > entry.created_at ? `Last edited: ${entry.updated_at}` : `Published: ${entry.created_at}`}</p>`;

            container.appendChild(element);

            const editBtn = element.querySelector('#btn-edit');
            editBtn.addEventListener('click', () => edit_entry(entry.id));
        });
    });
}

document.addEventListener('click', e => {
    const entryElement = e.target.closest('.entry-container');
    if (entryElement) {
        const allView = document.querySelector('.all-view');        
        const entryView = document.querySelector('.entry-view');

        allView.style.display = 'none';
        entryView.style.display = 'block';

        const entryId = entryElement.dataset.id

        fetch(`/journal/entry/${entryId}`)
        .then(response => response.json())
        .then(data => {
            const entry = data.entry;
            document.querySelector('.entry-view').innerHTML = 
            `<h1>${entry.title}</h1>
            <p>${entry.body}</p>
            <p>${entry.updated_at > entry.created_at ? `Last edited: ${entry.updated_at}` : `Published: ${entry.created_at}`}</p>
            ${entry.is_owner ? `<button class='btn' id='btn-edit'>Edit</button>` : ''}
            <button class='btn' id='btn-back'>Back to Entries List</button>`;

            document.querySelector('#btn-back').addEventListener('click', () => {
                if (entryView) entryView.style.display = 'none';
                if (allView) allView.style.display = 'block';
            });

            const editBtn = element.querySelector('#btn-edit');
            editBtn.addEventListener('click', () => edit_entry(entry.id));
        });
    }
});


function edit_entry(entry_id) {

}