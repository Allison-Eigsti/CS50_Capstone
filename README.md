# Virtual Journal
# Capstone Project for Web Development with Python and Javascript Course
—
Inspired by the many notebooks of journal entries that have piled up in my room, I decided to make a virtual journal for my capstone project. 

This journal has two main purposes: 
1. A private section where users can write/edit journal entries, save them to their library, and search for past entries using various filters
2. A public section that users can treat more like a blog, publishing entries that they are proud of for other app users to read


## Distinctiveness and Complexity
— 
The Virtual Journal is a reflective, user-focused application that is designed as a creative tool to engage in the practice of journaling. Unlike *Network*, which emphasizes social connections, the Virtual Journal is centered on the individual’s experience, prioritizing the user’s personal library as the default index view. A key feature is the **search tool**, which allows users to revisit their past entries, filtering by entry title, date, or mood tag. While the Virtual Journal does include a community feed for optional sharing, this application has been designed with **privacy as a primary concern**. Users can mark their entries as public or private, if they so desire, and optionally pin posts to display on their profile.

Security and privacy were central in the project’s design choices. The Virtual Journal enforces privacy rules **in the backend**, rather than relying on the frontend, by ensuring that *only* the owner of an entry can edit, delete, or change its visibility settings. This aims to prevent unauthorized access.

The Virtual Journal goes beyond the previous projects in terms of adding **complex UX/UI features** that make interaction seamless across devices. Virtual journal is a fully responsive application that includes flexible layouts, responsive containers, and features such as a mobile-friendly navigation menu that toggles open on smaller screens. 

Additionally, the Virtual Journal adds complex features that are meant to engage the user, and step outside the scope of the other projects. Such features include the **drag-and-drop mood tags** that users can select to describe what mood(s) they were feeling as they wrote a specific entry. Searches performed with the mood tag name will provide a list of entries that include that mood, so users can easily filter search results and find relevant entries. Additional UX enhancements include a **carousel of pinned entries** on the user’s profile and options for **personalization**, such as uploading a profile picture and bio.


## File Organization
—
The Virtual Journal application has the following file structure:
The root directory: project5
Project5 has 3 applications: journal, media, and accounts

```python
project5
├─ accounts
│  ├─ __init__.py
│  ├─ admin.py
│  ├─ apps.py
│  ├─ models.py
│  ├─ tests.py
│  ├─ urls.py
│  └─ views.py
├─ journal
│  ├─ static
│  │  └─ journal
│  │     ├─ index.js
│  │     ├─ reset.css
│  │     ├─ styles.css
│  │     └─ images
│  ├─ templates
│  │  └─ journal
│  │     ├─ community.html
│  │     ├─ edit_profile.html
│  │     ├─ index.html
│  │     ├─ layout.html
│  │     ├─ new.html
│  │     ├─ profile.html
│  │     └─ search_results.html
│  │  └─ registration
│  │     ├─ login.html
│  │     └─ register.html
│  ├─ __init__.py
│  ├─ admin.py
│  ├─ apps.py
│  ├─ forms.py
│  ├─ models.py
│  ├─ tests.py
│  ├─ urls.py
│  └─ views.py
├─ project5
│  ├─ __init__.py
│  ├─ asgi.py
│  ├─ settings.py
│  ├─ urls.py
│  └─ wsgi.py
├─ media
│  └─ images
├─ db.sqlite3
├─ manage.py
├─ README.md
└─ requirements.txt
```


### Project Folder: project5
—
The project5 folder is the standard Django application folder, which contains the settings.py, urls.py, asgi.py, and wsgi.py. The settings.py file includes some important configurations, such as authentication redirects and setup for user-uploaded media storage.

### Application: accounts
—
Since this project uses Django’s built-in auth system to handle user authentication. The accounts app extends it by providing a custom user registration form with corresponding views and URL routes.

### Application: journal
—
The journal application consists of the following relevant files and folders:
models.py: defines the Entry model for journal posts, Profile model for user profiles, MoodTags model for the emotion tags that users can select to tag entries with, and Follow which stores the follower/following relationships between users. 
forms.py: contains Django forms for writing new entries and updating user profiles
views.py: handles the main app logic: displays entries, searches past entries, creates new ones, edits/deletes entries (etc.)
urls.py: maps URL routes to their corresponding views
admin.py: registers models to the Django admin site

Folders:
templates/journal: contains HTML templates
Layout.html: renders the navigation bar
Index.html: Renders a list of users’ previous journal entries and, when a specific entry is clicked, displays a full view of the selected entry.
Community.html: Renders a list of all that have been marked public, and opens selected entries to render the full content.
New.html: Renders form for users to create new journal entries.
Profile.html: Renders users profiles and their pinned entries.
Edit_profile.html: Renders form that allows users to update their profile picture and bio.
Search_results.html: Displays a list of entries that fit the user’s search query.
static/journal:
index.js: Provides client-side interactivity and dynamic behavior, such as full entry rendering, managing toggle buttons, and drag-drop functionality.
Reset.css: Resets default browser styles.
Styles.css: Styles elements by specifying layout, color scheme, font and responsive behavior. 
static/journal/images:
Includes open and close button images on the mobile navigation bar.

### Folder: media
—
Inside the media folder is an images folder, which contains all user-uploaded photos for the users’ profile pictures. It also contains a default.png if the user chooses not to upload a photo.

## Getting Started
—

1. Make sure you have installed:
    - Python 3.8+
    - Python Package Manager (pip)

2. Clone the repository using GIT

    `git clone https://github.com/Allison-Eigsti/CS50_Capstone.git`

3. Navigate into the project folder

    `cd project5`

4. Activate the virtual environment depending on your operating system
    - Windows:
        `venv/Scripts/Activate.ps1`

    - macOS/Linux:
        `source venv/bin/activate`

5. Install django and dependencies
    `pip install django`
    `pip install -r requirements.txt`
    `python3 -m pip install Pillow`

6. Apply migrations and create a superuser
    `python3 manage.py migrate`
    `python3 manage.py createsuperuser`

7. Run development server
    `python3 manage.py runserver`

If your Django server is set up correctly, you should see the app running in your browser by visiting: 
[http://127.0.0.1:8000/login]

Note: Make sure to add the "/login" or you will not be able to begin navigating the application.

## What You Can Do
1. Register to make an account and log in
2. Create new journal entries and drag-and-drop the mood tags according to your mood for each entry
    - You can also mark entries as "Public", to share in the community feed, and/or as "Pinned", to save to your profile
3. View your past entries in "My Library"
4. Use the search bar to search your past entries by mood, date (YYYY-MM-DD), or title
5. Click on entries to view the full version
6. Edit your entries
7. Navigate to the community feed to view public entries
8. Visit other users profiles, follow them, and browse their pinned entries
9. Edit your profile picture and short bio



### Author 
Allison Eigsti, September 2025
