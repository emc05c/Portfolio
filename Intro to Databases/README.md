# Character Wiki

Authors: Eric Cunningham and Reed Sloan (Group 32)

## Description

Character Wiki is a database of fictional characters, the works they appear in, 
the universes those works are part of, and the creators of the works. There are 
four entity tables ('Characters', 'Works', 'Universes', 'Creators') and two 
intersection tables (CharacterAppearances and WorkCreators).

The Python class CharacterWikiDAO encapsulates all database connection handling 
and provides parameterized SELCT methods for every table, along with INSERT, UPDATE, 
and DELETE methods for the two intersection tables.

## Installation and dependencies

Software Requirements:
- Python 3 (python3)
- MySQL or MariaDB server
- Official MySQL Connector/Python Library:
bash
pip install mysql-connector-python

*Note: Depnding on your environment, you may need to use 'pip3' instead
of 'pip'. Official installation documentation is available at 
https://dev.mysql.com/doc/connector-python/en/connector-python-installation.html. 

Database setup:

1. Open your terminal and navigate ('cd') into the project folder containing 
'Fictional_Characters.sql' 
2. Log into the MySQL/MariaDB command line and create the database:
SQL:
CREATE DATABASE cs340_cunneric;
USE cs340_cunneric;
SOURCE Fictional_Characters.sql;

3. Verify that all six tables were created:
SQL:
SHOW TABLES;



## Steps to run the application

1. Configure Database Connection Settings
 - The connection settings in 'character_wiki_dao.py' and instantiated in 
 'run_character_wiki.py' use a machine-specific 'unix_socket' path ('/tmp/mysql.sock') 
 and placeholder credentials. 
 - Open 'run_character_wiki.py' or 'character_wiki_dao.py and update the 'unix_socket'
path (or replace with 'host' and 'port' if connecting over TCP), 'password', and 'database'
('cs340_cunneric') to match your local MySQL/MariaDB setup.
Run python run_character_wiki.py
2. Execute the Test Driver
bash
python3 run_character_wiki.py

## Expected output

See CLI_OUT.txt for the exact expected console output.

Description of Output:
Running run_character_wiki.py executes five numbered test sections and prints formatted results to the terminal:

[TEST 1] Read All Entities & Intersection Tables: Executes SELECT queries across all six tables (Universes, Creators, Works, Characters, CharacterAppearances, and WorkCreators), displaying all columns and joined names.

[TEST 2] Read Lookup Lists: Displays compact (ID, Name/Title) lookup pairs for characters, works, and creators.

[TEST 3] CharacterAppearances CRUD Operations: Inserts a new character-work link, demonstrates two distinct UPDATE variations (first changing WorkID, then toggling IsFirstAppearance to True), and deletes the test record while verifying that linked Characters and Works rows remain intact.

[TEST 4] WorkCreators CRUD Operations: Inserts a new work-creator link, demonstrates two distinct UPDATE variations (first changing CreatorID, then changing WorkID), and deletes the test record without causing delete anomalies.

[TEST 5] Failure Case Demonstration: Attempts to insert a duplicate (CharacterID, WorkID) pair into CharacterAppearances, demonstrating that the try...except block cleanly catches and reports the MySQL unique constraint integrity error.


## Acknowledgements

All of the code is our own. The DAO class is based off the PeopleDAO example from CS340
"Exploration - Designing a Python Class for Database CRUD Operations".

ChatGPT was asked "Please review run_character_wiki.py and tell me how it could be improved." 
It pointed out that run_character_wiki.py used a hardcoded id, which would break if the script is run more than once. 
ChatGPT provided a solution for using the id of the row it created.
 
