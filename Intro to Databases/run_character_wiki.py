"""Test Driver App for CharacterWikiDAO.
Demonstrates READ queries, CRUD operations on both intersection tables, and error handling"""

import mysql.connector
from character_wiki_dao import CharacterWikiDAO

#Initialize DAO
#dao = CharacterWikiDAO(
    #unix_socket='/tmp/mysql.sock',
    #user='cs340_cunneric',              
    #password='', 
    #database='cs340_cunneric'
#)

#LocalTesting
dao = CharacterWikiDAO(
    host='localhost',
    port=3306,
    user='root',
    password='',
    database='cs340_cunneric'
)

def print_rows(rows):
    """Helper function to display the outputs neatly"""
    for row in rows:
        print(row)

# READ all entities
print("Universes:")
print_rows(dao.get_all_universes())
print("Creators:")
print_rows(dao.get_all_creators())
print("Works:")
print_rows(dao.get_all_works())
print("Characters:")
print_rows(dao.get_all_characters())
print("CharacterAppearances:")
print_rows(dao.get_all_character_appearances())
print("WorkCreators:")
print_rows(dao.get_all_work_creators())

# look up the lists of ids and names
print("Character list:")
print_rows(dao.get_character_list())
print("Work list:")
print_rows(dao.get_work_list())
print("Creator list:")
print_rows(dao.get_creator_list())

# CREATE, UPDATE, DELETE on CharacterAppearances with two update varations
print("Add appearance (character 1, work 2):")
appearance_id = dao.add_character_appearance(1, 2, False)
print(appearance_id)
print_rows(dao.get_all_character_appearances())

print(f"Update appearance {appearance_id} Variation 1 (move it to work 3):")
print(dao.update_character_appearance(appearance_id, 1, 3, False))
print_rows(dao.get_all_character_appearances())

print(f"Update appearance {appearance_id} Variation 2 (toggle IsFirstAppearance to True):")
print(dao.update_character_appearance(appearance_id, 1, 2, True))
print_rows(dao.get_all_character_appearances())

print(f"Delete appearance {appearance_id}:")
print(dao.delete_character_appearance(appearance_id))
print_rows(dao.get_all_character_appearances())

# CREATE, UPDATE, DELETE on WorkCreators including two update variations
print("Add work creator (work 1, creator 2):")
work_creator_id = dao.add_work_creator(1, 2)
print(work_creator_id)
print_rows(dao.get_all_work_creators())

print(f"Update work creator {work_creator_id} Variation 1 (change to creator 3):")
print(dao.update_work_creator(work_creator_id, 1, 3))
print_rows(dao.get_all_work_creators())

print(f"Update work creator {work_creator_id} Variation 2 (change to work 2):")
print(dao.update_work_creator(work_creator_id, 2, 3))
print_rows(dao.get_all_work_creators())

print(f"Delete work creator {work_creator_id}:")
print(dao.delete_work_creator(work_creator_id))
print_rows(dao.get_all_work_creators())

#Failure Case: Duplicate entry exception handling
print("Duplicate entry Exception:")
try:
    dao.add_character_appearance(1, 1, True)
except mysql.connector.Error as err:
    print(f"Error: {err}")

dao.close()
