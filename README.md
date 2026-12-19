 
## #1: Project Overview  

The purpose of this project is to help frequent consumers of media organize and disseminate content. I initially started this project becasue of an initial challenge I was having in my own life of study, work and leisure. I often found myself downloading PDFs, mp4s of instructional videos, and mp3 of audiobooks only for them to get lost on the swathe of my downloads. While using cloud storate services and organized folder structures helps, I found it subpar.  
  
There is afterall, great variability with regards to how valuable something is as reference material, or how frequently you will share it. I wanted a quick way to access and delete downloaded materials while also keeping track of what is what with notes.  
  
Additionally, I often relied on external sites to perform various file conversion. The challenge is that conversion sites are unreliable. They frequently glitch out and go out of service. You also don't know whether the underlying code is malicious or not.  

So the purpose of this project is twofold: to make media downloads and file conversion more accessible, and to also make it less messy.

### The main features of this app include:

1. File downloading from media links
2. File conversions from local device
3. Within-app file (and file metadata) management

## #2: Technology Stack

### This project relies heavily on a diverse range of front and backend languagees and styling tools:
The backend primarily consits of python to connect everything together, do the core file conversions/media extractions, and send information to and from the SQL database. 

MySQL is used to host the database for all of the uploaded/extracted file metadata. The frontend is made with HTML and CSS. Javascript serves as an intermediary between the two, managing the toggling of buttons, and POST requests to python directly.

### While this project uses a lot of different packages, the most essential ones are as follows:
- Flask for management of the central app
- werkzeug.utils and os for file management and metadata extraction
- whisper, fitz, pypandoc, yt_dlp, pydub, pytubefix for file conversions
- And of course mysql.connector to create the user defined functions used throughout the programt to execute SQL from `sql_queries.py`

Finally, the MySQL connector this app intends users to rely on is the `MySQLWorkbench`

## #3: Project Structure

The most important folders for this app are as follows:
1. `app`
    a. `static`
    b. `templates`
  3. `database`

### The most important files directly in app are `app.py`, `conversions.py`, `db_access.py`, `sql_queries.py`
`app.py` houses the all of the Flask routes. These are in essence the frontend triggers that prompts:
- SQL querries
- File conversions
- Media extractions

It specifically works via: HTML buttons with specfiic button Ids –> getElementByIds/event listeners in the `static` .js files sending out POST requests –> `requests` from `app.py` is then being used with `Flask` @app.routes() to gather and compile the data therin to its respective relational tables via the `mysql.connector` and associated `sql_querries.py`

`conversion.py` is where all of the file conversion and extraction functions are housed. This includes:
- mp3 –> txt transcriptions
- mp4 –> mp3
- pdf –> epub
- twitter to mp4
- youtube to mp4

`db_access.py` is where local file management and database access code is housed.

`\static` is the next folder. it has two .js files: one is primarily just for managing various UI athestics like button toggling. `convert.js` is the main .js file from which all frontend uploads and button clicks go directly through to reach `app.py`. That is, this file has all the `fetch()` and `getElementbyId`/`addEventListeners` combos to complete the pipeline.

`\templates` is just where the html is. Using that phrasing becasue it is what Flask expects by default. Beyond that, it is just run of the mill HTML with some CSS. Might make the styling more frutiger aero as I continue to develop this project.

## #4: Prerequisites

For this app to work, the required programing language must be installed: [python 3.13](<https://www.python.org/downloads/>)or greater.
The following python packages and associated versions (as listed in `pyproject.toml`) must also be present.

[MySQL Workbench Community](https://downloads.mysql.com/archives/workbench/) (8.0.47 or higher) must be installed on the local device to run.
  
Finally, this app relies on the [uv lock](https://docs.astral.sh/uv/) package manager which must be present for all packages to work.

## #5: Configuration

On your local machine, the 5001 port must be available. While this port is not usually occupied on Windows, Mac or Linux, the port number in `__main__.py` must be changed to another port if it is occupied.

On MySQLConnector, a localhost instance must be active. To that end, the user must know their hostname and password as they will be prompted to provide these details on their end.

It is also reccomended that javascript remains unblocked on the browser of choice used to render the frontend.

## #6: Database Setup

If the configuration is correct, the database setup should be very straightforward: All required SQL queries to initiate the database are present in `\database\schema.sql` If the conversion database is already present on your chosen local instance, the app will detect this.

## #7: Run Instructions

After downloading Python 3.13+ and MySQL Workbench Community 8.0.47+, follow these steps to install:

1. First, check to verify that the 5001 port is not occupied (check with `lsof -i :5001` on macOS/Linux, or `netstat -ano | findstr :5001` on Windows)
2. After navigating to the app via terminal, run `chmod +x setup.sh` to ensure the script is executable.
3. Then run `./setup.sh` to run the setup 
This will download `uv lock` and run `uv sync` to install all Python dependencies into `.venv/`
4. After this, close and reopen your terminal to refresh. Then run `uv --version` to verify that the uv installation was successful
5. Ensure that **MySQL Workbench** is running:
Connect to a **localhost** instance. Have your hostname and password ready - the app will prompt you for them.
6. Start the app by running `uv run python -m app` on your terminal after navigating to app via `cd
7. Users will then be prompted to provide their SQL Connector password, hostname and username via the terminal.
7. Now, simply run the app by pasting the following into your browser of choice: `http://localhost:5001`

## #8: ERD and schema discussion
![alt text](docs/ERD.png)
This databse is relatively simple. It consists of 3 entity sets which are `media_type`, `media` and `conversion` 

`media_type` is for denoting the type of media present in output folder of the app. The reason why it is parsed out is because there can be lots of duplicates for the file type. It is treated as a reference table.

`media` is the core table in this relational database and has information about the file itself

`conversion` is a child table has information about the conversion (assuming a conversion happened).

`type_id`, `media_id` and `conversion_id` are the primary keys and they are all surrogate.

### There are several forigen keys as well:

- In the `conversion` table, `media_id` is a forigen key
- In the `media` table, `type_id` is a forigen key
- `media_type` has no forigen keys

### Relationships are as follows
 - media_type → media
 - media → conversion

Both of these are one to many relationships that are mandatory on child side. There are also many implicit checks: `media_type` must always be supplied, and everything but `notes`, `stored_at` and `media_link` are required.

### Checks
A few checks are included with the `schema.sql` to help ensure data integrity. two are for making sure that `type_name` and `file_name` are not empty. With my current configuration, it is unlikely this would happen as my python libraries always extract the names. 

But if I expand the app in the future to include other file types or media extractions, there might be some cases where `file_name` is not collected. This will in essence break the search feature on the frontend. It is also possible for a download to not happen or become corrupted such that file size is zero. In such cases, I do not want associated data to be stored.

# #9: CRUD guide

### To **Create**, users must rely on the following steps

- To either perform a conversion _OR_ a download via youtube to twitter media link:

![alt text](screenshots/Uploading.png)  

![alt text](screenshots/Conversion_Successful.png)
## Once conversion is successful, the user will get the above message^ 
- And the associated metadata will be stored to the SQL database and rendered in the HTML table below. 
The actual file result will be stored at `app/outputs` within the app.

![alt text](screenshots/Table_Display.png)  
  
## **Delete**  is performed by going to the actions column of the HTML table. 

- There is a button here which corresponds to deletions:

![alt text](screenshots/Delete_Action.png)
## Once clicking on this button for a corresponding row:

The user will be prompted with verification as to whether they want to delete the row or not:
  
![alt text](screenshots/Delete.png)
### **Update** is performed in two different ways: 

Either the notes column for a given entity, or the link column can be altered to update the source of downloaded media:

![alt text](screenshots/Notes_Action.png)
  
![alt text](screenshots/Link_Action.png)

### Followed by a corresponding prompt to update either the link or notes. 

When this is performed, it of course also updates it in the database

![alt text](screenshots/Enter_Link.png)  

## Reading happens via the HTML table display
- Filtering by media name (`file_name` from the `media` table in SQL) is also possible:  
  
![alt text](screenshots/Filter_Action.png)

## #10: JOIN Report

The above table is the result of a particular join of multiple tables. Specifically, `SELECT_CONVERSION_ROWS`from `sql_queries.py`

The tables that were joined were the following from `media`:
- media_id
- file_name
- media_link
- notes

And then these from `conversion`:
- file_size_mb
- output_path
- converted_at