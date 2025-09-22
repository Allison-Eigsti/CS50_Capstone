let currentFeed = 'personal';
let currentEntry = null;

document.addEventListener('DOMContentLoaded', function() {
    const personalFeed = document.querySelector('#my-feed');
    if (personalFeed) load_entries(personalFeed, 'personal');

    const communityFeed = document.querySelector('#community-feed');
    if (communityFeed) load_entries(communityFeed, 'community');

    // Small screen size primary nav drop-down menu
    const navToggle = document.querySelector('.mobile-nav-toggle');
    const primaryNav = document.querySelector('.primary-navigation');
    const primaryHeader = document.querySelector('.primary-header');

    navToggle.addEventListener('click', () => {
        const isVisible = primaryNav.hasAttribute('data-visible');

        if (isVisible) {
            primaryNav.removeAttribute('data-visible');
            primaryHeader.removeAttribute('data-overlay');
            navToggle.classList.remove('open');
            navToggle.setAttribute('aria-expanded', 'false');
        } else {
            primaryNav.setAttribute('data-visible', '');
            primaryHeader.setAttribute('data-overlay', '');
            navToggle.classList.add('open');
            navToggle.setAttribute('aria-expanded', 'true');
        }
    });

    // Ensure back buttons work throughout app
    const entryView = document.querySelector('.entry-view');
    if (entryView) {
        document.querySelector('.entry-view').addEventListener('click', (e) => {
            if (e.target.id === 'btn-back') {
                entryView.style.display ='none';
                const allView = document.querySelector('.all-view');
                if (allView) allView.style.display = 'block';
            }
        });
    }

    // Toggle Follw Status on Profile Page
    const followBtn = document.querySelector('#follow-btn');
    if (followBtn) {
        followBtn.addEventListener('click', () => {
            const userId = window.location.pathname.split('/')[3];
            fetch(`/journal/profile/${userId}/follow-toggle/`, {
                method: 'POST',
                headers: {
                    'X-CSRFToken': getCookie('csrftoken'),
                    'Content-Type': 'application/json'
                }
            })
            .then(response => response.json())
            .then(data => {
                if (data.success) {
                    followBtn.textContent = data.is_following ? 'Unfollow' : 'Follow';
                    const followersCountBtn = document.querySelector('#followers-count'); 
                    if (followersCountBtn) followersCountBtn.textContent = data.followers_count;
                } else {
                    alert(data.error);
                }
            });
        });
    }

    // Profile Page Carousel
    const track = document.querySelector('.carousel-track');
    const slides = document.querySelectorAll('.carousel-item');

    const nextBtn = document.querySelector('.carousel-button--right');
    const prevBtn = document.querySelector('.carousel-button--left');

    if (track && slides.length > 0) {
        let index = 0;

        function showSlide(n) {
            index = (n + slides.length) % slides.length;
            track.style.transform = `translateX(-${index * 100}%)`;
        }

        if (nextBtn) nextBtn.addEventListener('click', () => showSlide(index + 1));
        if (prevBtn) prevBtn.addEventListener('click', () => showSlide(index - 1));
    }

    // Mood Tag Drag and Drop Functionality for New Entries
    const available = document.getElementById('available-moods');
    const selected = document.getElementById('selected-moods');
    const hidden = document.getElementById('id_mood_tags');

    if (!available || !selected || !hidden) return;
    
    let draggedItemId = null;

    available.addEventListener('dragstart', e => {
        if (e.target.classList.contains('mood-item')) {
            console.log('Dragging:', e.target.dataset.id);
            draggedItemId = e.target.dataset.id;
            e.dataTransfer.effectAllowed = 'move';
        }
    });

    selected.addEventListener('dragover', e => {
        e.preventDefault();
    });

    selected.addEventListener('drop', e => {
        e.preventDefault();
        if (!draggedItemId) return;
    
        if (!Array.from(selected.children).some(li => li.dataset.id === draggedItemId)) {
            const item = available.querySelector(`.mood-item[data-id='${draggedItemId}']`);
            if (item) {
                selected.appendChild(item.cloneNode(true));
                updateHiddenInput();
            }
        }
        draggedItemId = null;
    });

    function updateHiddenInput() {
        hidden.value = Array.from(selected.children).map(li => li.dataset.id).join(',');
    }
});

// Displays list of entries on personal and community feeds
function load_entries(container, feedType, page = 1) {
    container.innerHTML = '';
    const paginationContainer = document.querySelector(`#${container.id}-pagination`);
    paginationContainer.innerHTML = '';

    fetch(`/journal/entries?feed=${feedType}&page=${page}`)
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
            const authorInfo = feedType === 'community' ? `<a class="username-link" href="/journal/profile/${entry.user_id}">${entry.user}</a>
            ${entry.is_owner ? `<button class='btn btn-edit'>Edit</button>
                                <button class='btn btn-delete'>Delete</button>` : ''}` : '';

            element.innerHTML = 
            `<header class="preview-header"><h3>${entry.title}</h3>
            <div class="author-info">${authorInfo}</div></header>
            <p class="body-preview">${entry.body.slice(0, 200)}${entry.body.length > 200 ? '...' : ''}</p>
            <p>${entry.updated_at > entry.created_at ? `Last edited: ${entry.updated_at}` : `Published: ${entry.created_at}`}</p>`;

            container.appendChild(element);

            // Add event listener to feed view edit btn
            const editBtn = element.querySelector('.btn-edit');
             if (editBtn) editBtn.addEventListener('click', () => editEntry(entry.id));

             // Add event listener to feed view delete btn
            const deleteBtn = element.querySelector('.btn-delete');
            if (deleteBtn) deleteBtn.addEventListener('click', () => deleteEntry(entry.id));
        });

        // Pagination controls
        if (data.total_pages > 1) {
            if (data.has_previous) {
                const prevBtn = document.createElement('button');
            prevBtn.innerText = 'Previous';
            prevBtn.className = 'btn btn-prev';
            prevBtn.addEventListener('click', () => load_entries(container, feedType, data.page_number - 1));
            paginationContainer.appendChild(prevBtn);
            }
        }

        const pageInfo = document.createElement('span');
        pageInfo.innerText = ` Page ${data.page_number} of ${data.total_pages} `
        paginationContainer.appendChild(pageInfo);

        if (data.has_next) {
            const nextBtn = document.createElement('button');
            nextBtn.innerText ='Next';
            nextBtn.className = 'btn btn-next';
            nextBtn.addEventListener('click', () => load_entries(container, feedType, data.page_number + 1));
            paginationContainer.appendChild(nextBtn);
        }
    });
}

// Open entry view

document.addEventListener('click', e => {
    const entryElement = e.target.closest('.entry-container');
    if (entryElement) {
        const allView = document.querySelector('.all-view');        
        const entryView = document.querySelector('.entry-view');

        if (allView) allView.style.display = 'none';
        if (entryView) entryView.style.display = 'block';

        const entryId = entryElement.dataset.id

        fetch(`/journal/entry/${entryId}`)
        .then(response => response.json())
        .then(data => {
            const entry = data.entry;

            if (entryView) {
                let moodHTML = '';
                if (entry.mood_tags && entry.mood_tags.length > 0) {
                    moodHTML = `<p class='entry-moods'>Moods: ${entry.mood_tags.map(m => `<span class='mood-badge' style='background-color: ${m.color}'>${m.name}</span>`).join(' ')}</p>`;
                }

                entryView.innerHTML = 
                `<h1>${entry.title}</h1>
                <p class='entry-body'>${entry.body}</p>
                ${moodHTML}
                <p>${entry.updated_at > entry.created_at ? `Last edited: ${entry.updated_at}` : `Published: ${entry.created_at}`}</p>
                ${entry.is_owner ? `<button class='btn btn-edit'>Edit</button>
                    <button class='btn btn-delete'>Delete</button>` : ''}
                <button class='btn' id='btn-back'>Back to Previous Page</button>`;
    
                // Add event handler to entry view edit btn
                const editBtn = entryView.querySelector('.btn-edit');
                if (editBtn) editBtn.addEventListener('click', () => editEntry(entry.id));
    
                 // Add event listener to feed view delete btn
                 const deleteBtn = entryView.querySelector('.btn-delete');
                 if (deleteBtn) deleteBtn.addEventListener('click', () => deleteEntry(entry.id));
            }
        });
    }
});

// Retrieve Pre-edited Entry Data (depending on which type of edit button was clicked on: feed-view or entry-view)
function editEntry(entryId) {
    const entryView = document.querySelector('.entry-view');

    //If edit button was clicked on feed (entry preview), then load that entry with pre-edited content
    if (!entryView.dataset.entryId || entryView.dataset.entryId !== entryId.toString()) {
        fetch(`/journal/entry/${entryId}`)
        .then (response => response.json())
        .then (data => {
            currentEntry = data.entry
            showEditForm(currentEntry);
        });

        //If edit button was clicked on in entry view, use currently populated info. for showEditForm function
    } else {
        currentEntry = {
            id: entryView.dataset.entryId,
            title: entryView.querySelector('h1').textContent,
            body: entryView.querySelector('.entry-body').textContent,
            public: entryView.dataset.public === 'true',
            pinned: entryView.dataset.pinned === 'true'
        }
        showEditForm(currentEntry);
    };
}

// Display Pre-edited Data in Edit Form
function showEditForm(entry) {
    const entryView = document.querySelector('.entry-view');

    entryView.dataset.entryId = entry.id;
    entryView.dataset.public = entry.public;
    entryView.dataset.pinned = entry.pinned;

    entryView.innerHTML = 
    `<form class="edit-form container" id='edit-form'>
        <input class='title' type='text' name='title' value='${entry.title}'>
        <label>
            <input type='checkbox' name='public' ${entry.public ? 'checked' : ''}> Public
        </label>
        <label>
            <input type='checkbox' name='pinned' ${entry.pinned ? 'checked' : ''}> Pinned
        </label>
        <textarea class='entry-textarea' name='body'>${entry.body}</textarea>
        <button type='submit' class='btn'>Save</button>
        <button type='button' class='btn' id='cancel-edit'>Cancel</button>
        </form>`;
    document.querySelector('#cancel-edit').addEventListener('click', () => {
        renderEntryView(currentEntry);
    });
}

// Make PUT request on submit of Edit Form
document.addEventListener('submit', (e) => {
    if (e.target.matches('#edit-form')) {
        e.preventDefault();
        console.log("Submitting edit form", currentEntry);
        const formData = new FormData(e.target);

        if (!currentEntry || !currentEntry.id) {
            console.error("No current entry ID set!");
            return;
        }
        
        fetch(`/journal/edit/${currentEntry.id}`, {
            method: 'PUT',
            headers: {
                'X-CSRFToken': getCookie('csrftoken'),
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                title: formData.get('title'),
                body: formData.get('body'),
                public: formData.get('public') === 'on',
                pinned: formData.get('pinned') === 'on'
            })
        })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                currentEntry = data.entry;
                renderEntryView(currentEntry);
            } else {
                alert(data.error);
            }
        });
    }
});

// If PUT Request Successful, Display Updated Entry
function renderEntryView(entry) {
    const entryView = document.querySelector('.entry-view');

    entryView.dataset.entryId = entry.id;
    entryView.dataset.public = entry.public;
    entryView.dataset.pinned = entry.pinned;
    currentEntry = entry;

    entryView.innerHTML = `<h1>${entry.title}</h1>
    <p class='entry-body'>${entry.body}</p>
    <p>${entry.updated_at ? `Last edited: ${entry.updated_at}` : `Published: ${entry.created_at}`}</p>
    ${entry.is_owner ? `<button class='btn btn-edit'>Edit</button>` : ''}
    <button class='btn' id='btn-back'>Back to Previous Page</button>`;

    const editBtn = entryView.querySelector('.btn-edit');
    if (editBtn) editBtn.addEventListener('click', () => editEntry(entry.id));

}


// Helper Functions

function deleteEntry(entryId) {
    if (!confirm("Are you sure you want to delete this entry?")) return;

    fetch(`/journal/delete/${entryId}`, {
        method: 'DELETE',
        headers: {
            'X-CSRFToken': getCookie('csrftoken')
        }
    })
    .then (response => response.json())
    .then (data => {
        if (data.success) {
            alert("Entry successfully deleted.")

            document.querySelector('.entry-view').style.display = 'none';
            document.querySelector('.all-view').style.display = 'block';
            const personalFeed = document.querySelector('#my-feed');
            if (personalFeed) load_entries(personalFeed, 'personal');
        } else {
            alert(data.error);
        }
    });
}

function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let cookie of cookies) {
            cookie = cookie.trim();
            if (cookie.startsWith(name + '=')) {
                cookieValue = decodeURIComponent(cookie.slice(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}
