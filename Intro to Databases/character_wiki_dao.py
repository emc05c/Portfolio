"""
Data Access Object (DAO) for the Character Wiki Database
"""
import mysql.connector

class CharacterWikiDAO:
    """Provides CRUD operations for the Character Wiki Database."""

    def __init__(
        self,
        host="localhost",
        port=3306,
        user="cs340_cunneric",
        password="",
        database="cs340_character_wiki",
        unix_socket=None,
    ):
        """Initialize the database connection internally."""
        connection_args = {
            "user": user,
            "password": password,
            "database": database,
        }
        if unix_socket:
            connection_args["unix_socket"] = unix_socket
        else:
            connection_args["host"] = host
            connection_args["port"] = port

        self.db = mysql.connector.connect(**connection_args)

    def close(self):
        """Close the database connection if open."""
        if self.db and self.db.is_connected():
            self.db.close()

    # Internal Helper Methods
    def _execute_read(self, sql, params=None):
        """Execute a SELECT query and return all rows as dictionaries."""
        cursor = self.db.cursor(dictionary=True)
        try:
            cursor.execute(sql, params or ())
            return cursor.fetchall()
        finally:
            cursor.close()

    def _execute_write(self, sql, params=None, return_last_id=False):
        """Execute INSERT, UPDATE, DELETE query, commit and return row metadata."""
        cursor = self.db.cursor()
        try: 
            cursor.execute(sql, params or ())
            self.db.commit()
            return (cursor.lastrowid if return_last_id else cursor.rowcount)
        except mysql.connector.Error:
            self.db.rollback()
            raise
        finally:
            cursor.close()

    # Entity READ (SELECT) Operations

    def get_all_universes(self):
        """Retrieve all universes ordered alphabetically by name."""
        sql = """
            SELECT UniverseID, UniverseName, Description, WikiPageBody
            FROM Universes
            ORDER BY UniverseName
            """
        return self._execute_read(sql)

    def get_all_creators(self):
        """Retrieve all creators ordered alphabetically by full name."""
        sql = """
            SELECT CreatorID, FullName, Biography, WikiPageBody
            FROM Creators
            ORDER BY FullName
            """
        return self._execute_read(sql)

    def get_all_works(self):
        """Retrieve all works along with their associated universe name."""
        sql = """
            SELECT Works.WorkID,
                   Works.Title,
                   Works.MediaType,
                   Works.ReleaseYear,
                   Works.Description,
                   Works.WikiPageBody,
                   Universes.UniverseName
            FROM Works
                   LEFT JOIN Universes ON Works.UniverseID = Universes.UniverseID
            ORDER BY Works.Title
            """
        return self._execute_read(sql)

    def get_all_characters(self):
        """Retrieve all characters along with their biographical details and universe name."""
        sql = """
            SELECT Characters.CharacterID,
                   Characters.FullName,
                   Characters.Alias,
                   Characters.Species,
                   Characters.Birthday,
                   Characters.Origin,
                   Characters.Gender,
                   Characters.Occupation,
                   Characters.WikiPageBody,
                   Universes.UniverseName
            FROM Characters
                   LEFT JOIN Universes ON Characters.UniverseID = Universes.UniverseID
            ORDER BY Characters.FullName
            """
        return self._execute_read(sql)

    def get_all_character_appearances(self):
        """Retrieve all character appearances joined with character names and work titles."""
        sql = """
            SELECT CharacterAppearances.CharacterAppearanceID,
                   Characters.FullName,
                   Works.Title,
                   CharacterAppearances.IsFirstAppearance
            FROM CharacterAppearances
                   INNER JOIN Characters ON CharacterAppearances.CharacterID = Characters.CharacterID
                   INNER JOIN Works ON CharacterAppearances.WorkID = Works.WorkID
            ORDER BY Characters.FullName, Works.Title
            """
        return self._execute_read(sql)

    def get_all_work_creators(self):
        """Retrieve all work creator associations joined with work titles and creator names."""
        sql = """
            SELECT WorkCreators.WorkCreatorID, Works.Title, Creators.FullName
            FROM WorkCreators
                   INNER JOIN Works ON WorkCreators.WorkID = Works.WorkID
                   INNER JOIN Creators ON WorkCreators.CreatorID = Creators.CreatorID
            ORDER BY Works.Title, Creators.FullName
            """
        return self._execute_read(sql)

    # Lookup List Queries

    def get_character_list(self):
        """Retrieve a list of CharacterID and FullName values."""
        sql = "SELECT CharacterID, FullName FROM Characters ORDER BY CharacterID"
        return self._execute_read(sql)

    def get_work_list(self):
        """Retrieve a list of WorkID and Title values."""
        sql = "SELECT WorkID, Title FROM Works ORDER BY WorkID"
        return self._execute_read(sql)

    def get_creator_list(self):
        """Retrieve a list of CreatorID and FullName values."""
        sql = "SELECT CreatorID, FullName FROM Creators ORDER BY CreatorID"
        return self._execute_read(sql)

    # Intersection Table 1: CharacterAppearances CRUD Operations
    
    def add_character_appearance(self, character_id, work_id, is_first_appearance):
        """Insert a new CharacterAppearance record and return generated ID."""
        sql = """
              INSERT INTO CharacterAppearances (CharacterID, WorkID, IsFirstAppearance)
              VALUES (%s, %s, %s)
              """
        return self._execute_write(sql, (character_id, work_id, is_first_appearance), return_last_id=True)

    def update_character_appearance(self, appearance_id, character_id, work_id, is_first_appearance):
        """Update an existing CharacterAppearance record and return the number of affected rows."""
        sql = """
            UPDATE CharacterAppearances
            SET CharacterID=%s,
                WorkID=%s,
                IsFirstAppearance=%s
            WHERE CharacterAppearanceID = %s
            """
        return self._execute_write(sql, (character_id, work_id, is_first_appearance, appearance_id))

    def delete_character_appearance(self, appearance_id):
        """Delete a CharacterAppearance record by ID without deleting linked entities."""
        sql = "DELETE FROM CharacterAppearances WHERE CharacterAppearanceID=%s"
        return self._execute_write(sql, (appearance_id,))

    # Intersection Table 2: WorkCreators CRUD Operations
    def add_work_creator(self, work_id, creator_id):
        """Insert a new WorkCreator record and return generated ID."""
        sql = """
              INSERT INTO WorkCreators (WorkID, CreatorID)
              VALUES (%s, %s)
              """
        return self._execute_write(sql, (work_id, creator_id), return_last_id=True)

    def update_work_creator(self, work_creator_id, work_id, creator_id):
        """Update an existing WorkCreator record and return the number of affected rows."""
        sql = """
            UPDATE WorkCreators
            SET WorkID=%s,
                CreatorID=%s
            WHERE WorkCreatorID = %s
            """
        return self._execute_write(sql, (work_id, creator_id, work_creator_id))

    def delete_work_creator(self, work_creator_id):
        """Delete a WorkCreator record by ID without deleting linked entities."""
        sql = "DELETE FROM WorkCreators WHERE WorkCreatorID=%s"
        return self._execute_write(sql, (work_creator_id,))
