**# Virtual Journal**
# Capstone Project for Web Development with Python and Javascript Course
—
Inspired by the many notebooks of journal entries that have piled up in my room, I decided to make a virtual journal for my capstone project. 

This journal has two main purposes: 
A private section where users can write/edit journal entries, save them to their library, and search for past entries using various filters
A public section that users can treat more like a blog, publishing entries that they are proud of for other app users to read


**##Distinctiveness and Complexity**
— 
The Virtual Journal is a reflective, user-focused application that is designed as a creative tool to engage in the practice of journaling. Unlike *Network*, which emphasizes social connections, the Virtual Journal is centered on the individual’s experience, prioritizing the user’s personal library as the default index view. A key is the **search tool**, which allows users to revisit their past entries, filtering by entry title, date, or mood tag. While the Virtual Journal does include a community feed for optional sharing, this application has been designed with **privacy as a primary concern**. Users can mark their entries as public or private, if they so desire, and optionally pin posts to display on their profile.

Security and privacy were central in the project’s design choices. The Virtual Journal enforces privacy rules **in the backend**, rather than relying on the frontend, by ensuring that *only* the owner of an entry can edit, delete, or change its visibility settings. This aims to prevent unauthorized access.

The Virtual Journal goes beyond the previous projects in terms of adding **complex UX/UI features** that make interaction seamless across devices. Virtual journal is a fully responsive application that includes flexible layouts, responsive containers, and features such as a mobile-friendly navigation menu that toggles open on smaller screens. 

Additionally, the Virtual Journal adds features that are meant to engage the user, such as the **drag-and-drop mood tags** that users can select to describe what mood(s) they were feeling as they wrote a specific entry. Searches performed with the mood tag name will provide a list of entries that include that mood, so users can easily filter search results and find relevant entries. Additional UX enhancements include a **carousel of pinned entries** on the user’s profile and options for **personalization**, such as uploading a profile picture and bio.

**## File Organization**
—
The Virtual Journal application has the following file structure:
The root directory: project5
Project5 has 3 applications: journal, media, and accounts

**###Project Folder: project5**
—
The project5 folder is the standard Django application folder, which contains the settings.py, urls.py, asgi.py, and wsgi.py. The settings.py file includes some important configurations, such as authentication redirects and setup for user-uploaded media storage.

**###Application: accounts**
—
Since this project uses Django’s built-in auth system to handle user authentication. The accounts app extends it by providing a custom user registration form with corresponding views and URL routes.

**###Application: journal**
—
The journal application consists of the following relevant files and folders:
models.py: defines the Entry model for journal posts, Profile model for user profiles, MoodTags model for the emotion tags that users can select to tag entries with, and Follow which stores the follower/following relationships between users. 
forms.py :contains Django forms for writing new entries and updating user profiles
views.py: handles the main app logic: displays entries, searches past entries, creates new ones, edits/deletes entries (etc.)
urls.py: maps URL routes to their corresponding views
admin.py: registers models to the Django admin site

Folders:
templates/journal:
Layout.html: 



**###Folder: media**
—
Inside the media folder is an images folder, which contains all user-uploaded photos for the users’ profile pictures. It also contains a default.png if the user chooses not to upload a photo.

**## Getting Started**
—

