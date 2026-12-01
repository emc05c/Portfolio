-- Character Wiki Database DML
-- Team 32
-- Members: Eric Cunningham, Reed Sloan
-- The %s placeholders are filled in by the Python application (CharacterWikiDAO).

# Select query to get all universes
SELECT UniverseID, UniverseName, Description, WikiPageBody
FROM Universes
ORDER BY UniverseName;

# Select query to get all creators
SELECT CreatorID, FullName, Biography, WikiPageBody
FROM Creators
ORDER BY FullName;

# Select query to get all works with the name of their universe
SELECT Works.WorkID, Works.Title, Works.MediaType, Works.ReleaseYear,
       Works.Description, Works.WikiPageBody, Universes.UniverseName
FROM Works
LEFT JOIN Universes ON Works.UniverseID = Universes.UniverseID
ORDER BY Works.Title;

# Select query to get all characters with the name of their universe
SELECT Characters.CharacterID, Characters.FullName, Characters.Alias,
       Characters.Species, Characters.Birthday, Characters.Origin,
       Characters.Gender, Characters.Occupation, Characters.WikiPageBody,
       Universes.UniverseName
FROM Characters
LEFT JOIN Universes ON Characters.UniverseID = Universes.UniverseID
ORDER BY Characters.FullName;

# Select query to get all character appearances (Characters M:N Works)
SELECT CharacterAppearances.CharacterAppearanceID, Characters.FullName,
       Works.Title, CharacterAppearances.IsFirstAppearance
FROM CharacterAppearances
INNER JOIN Characters ON CharacterAppearances.CharacterID = Characters.CharacterID
INNER JOIN Works ON CharacterAppearances.WorkID = Works.WorkID
ORDER BY Characters.FullName, Works.Title;

# Select query to get all work creators (Works M:N Creators)
SELECT WorkCreators.WorkCreatorID, Works.Title, Creators.FullName
FROM WorkCreators
INNER JOIN Works ON WorkCreators.WorkID = Works.WorkID
INNER JOIN Creators ON WorkCreators.CreatorID = Creators.CreatorID
ORDER BY Works.Title, Creators.FullName;

# Select queries to get the id and name of each character, work, and creator
# so the user can pick a relationship without knowing the primary keys
SELECT CharacterID, FullName FROM Characters ORDER BY CharacterID;
SELECT WorkID, Title FROM Works ORDER BY WorkID;
SELECT CreatorID, FullName FROM Creators ORDER BY CreatorID;

# Insert query to add a character appearance
INSERT INTO CharacterAppearances (CharacterID, WorkID, IsFirstAppearance)
VALUES (%s, %s, %s);

# Update query to modify a character appearance
UPDATE CharacterAppearances
SET CharacterID=%s, WorkID=%s, IsFirstAppearance=%s
WHERE CharacterAppearanceID=%s;

# Delete a character appearance using its id
DELETE FROM CharacterAppearances WHERE CharacterAppearanceID=%s;

# Insert query to add a work creator
INSERT INTO WorkCreators (WorkID, CreatorID)
VALUES (%s, %s);

# Update query to modify a work creator
UPDATE WorkCreators
SET WorkID=%s, CreatorID=%s
WHERE WorkCreatorID=%s;

# Delete a work creator using its id
DELETE FROM WorkCreators WHERE WorkCreatorID=%s;
