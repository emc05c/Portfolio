-- Character Wiki Database DDL & Sample Data
-- Team 32
-- Members: Eric Cunningham, Reed Sloan

SET FOREIGN_KEY_CHECKS = 0;
SET AUTOCOMMIT = 0;
START TRANSACTION;

-- Drop tables in reverse order of dependencies
DROP TABLE IF EXISTS WorkCreators;
DROP TABLE IF EXISTS CharacterAppearances;
DROP TABLE IF EXISTS Characters;
DROP TABLE IF EXISTS Works;
DROP TABLE IF EXISTS Creators;
DROP TABLE IF EXISTS Universes;

-- 1. Universes Table first because parent table
CREATE TABLE Universes (
    UniverseID INT AUTO_INCREMENT,
    WikiPageBody TEXT NOT NULL,
    UniverseName VARCHAR (100) NOT NULL,
    Description TEXT NULL,
    PRIMARY KEY (UniverseID)
);

-- 2. Creators Table
CREATE TABLE Creators (
    CreatorID INT AUTO_INCREMENT,
    WikiPageBody TEXT NOT NULL,
    FullName VARCHAR (100) NOT NULL,
    Biography TEXT NULL,
    PRIMARY KEY (CreatorID)
);

-- 3. Works Table and Delete Set Null
-- If a Universe ID changes, associated Characters will update automatically.
-- If a parent Universe is deleted, the Work remains in the database as a standalone work with UniverseID NULL
CREATE TABLE Works (
    WorkID INT AUTO_INCREMENT,
    WikiPageBody TEXT NOT NULL,
    Title VARCHAR (150) NOT NULL,
    MediaType VARCHAR (50) NOT NULL,
    ReleaseYear INT NULL,
    Description TEXT NULL,
    UniverseID INT NULL,
    PRIMARY KEY (WorkID),
    FOREIGN KEY (UniverseID) REFERENCES Universes(UniverseID)
        ON UPDATE CASCADE ON DELETE SET NULL
);

-- 4. Characters Table with Cascade on Update Cascade and Delete Set Null
-- If a Universe ID changes, associated Characters will update automatically.
-- If a parent Universe is deleted, the Character record remains but its UniverseID is set to NULL.
CREATE TABLE Characters (
    CharacterID INT AUTO_INCREMENT,
    WikiPageBody TEXT NOT NULL,
    FullName VARCHAR (100) NOT NULL,
    Alias VARCHAR (100) NULL,
    Species VARCHAR (50) NULL,
    Birthday VARCHAR (50) NULL,
    Origin VARCHAR (200) NULL,
    Gender VARCHAR (30) NULL,
    Occupation VARCHAR (100) NULL,
    UniverseID INT NULL,
    PRIMARY KEY (CharacterID),
    FOREIGN KEY (UniverseID) REFERENCES Universes(UniverseID)
        ON UPDATE CASCADE ON DELETE SET NULL
);

-- 5.CharacterAppearances Table (Intersection table of Characters & Works) with Cascade on Update Cascade and Delete Cascade
-- This is an intersection table, so it should Cascade on update.
-- If  the referenced Character or Work is deleted, the corresponding appearance row automatically cascades and deletes to prevent orphaned records.
CREATE TABLE CharacterAppearances (
    CharacterAppearanceID INT AUTO_INCREMENT,
    CharacterID INT NOT NULL,
    WorkID INT NOT NULL,
    IsFirstAppearance BOOLEAN NOT NULL DEFAULT FALSE,
    PRIMARY KEY (CharacterAppearanceID),
    FOREIGN KEY (CharacterID) REFERENCES Characters(CharacterID)
        ON UPDATE CASCADE ON DELETE CASCADE,
    FOREIGN KEY (WorkID) REFERENCES Works(WorkID)
        ON UPDATE CASCADE ON DELETE CASCADE,
    CONSTRAINT unique_character_work UNIQUE (CharacterID, WorkID)
);

-- 6. WorkCreators Table (Intersection table of Works & Creators) with Cascade on Update Cascade and Delete Cascade
-- This is an intersection table, so it should Cascade on update.
-- If  Work or a Creator is deleted, it cascades and deletes to maintain referential integrity.
CREATE TABLE WorkCreators (
    WorkCreatorID INT AUTO_INCREMENT,
    WorkID INT NOT NULL,
    CreatorID INT NOT NULL,
    PRIMARY KEY (WorkCreatorID),
    FOREIGN KEY (WorkID) REFERENCES Works(WorkID)
        ON UPDATE CASCADE ON DELETE CASCADE,
    FOREIGN KEY (CreatorID) REFERENCES Creators(CreatorID)
        ON UPDATE CASCADE ON DELETE CASCADE,
    CONSTRAINT unique_work_creator UNIQUE (WorkID, CreatorID)
);

-- --- SAMPLE DATA INSERTS ---

-- Universes Data
INSERT INTO Universes (WikiPageBody, UniverseName, Description) VALUES
(
    'Welcome to Wizarding World wiki page.', 
    'Wizarding World', 
    'A magical universe created by J.K. Rowling featuring hidden magical societies.'
),
(
    'Welcome to the Marvel Universe wiki page.', 
    'Marvel Universe', 
    'A shared fictional universe where superheroes operate on Earth-616.'
),
(
    'Welcome to Middle-earth wiki page.', 
    'Middle-earth', 
    'The fictional setting of J.R.R. Tolkien''s legendarium.'
);

-- Creators Data
INSERT INTO Creators (WikiPageBody, FullName, Biography) VALUES
(
    'Creator profile for J.K. Rowling.', 
    'J.K. Rowling', 
    'British author best known for the Harry Potter fantasy series.'
),
(
    'Creator profile for Stan Lee.', 
    'Stan Lee', 
    'American comic book writer, editor, and publisher for Marvel Comics.'
),
(
    'Creator profile for J.R.R. Tolkien.', 
    'J.R.R. Tolkien', 
    'English writer, poet, and philologist, author of The Lord of the Rings.'
);

-- Works Data
INSERT INTO Works (WikiPageBody, Title, MediaType, ReleaseYear, Description, UniverseID) VALUES
(
    'Book wiki page for Sorcerer''s Stone.', 
    'Harry Potter and the Sorcerer''s Stone', 
    'Book', 
    1997, 
    'The first novel in the Harry Potter series.', 
    (SELECT UniverseID FROM Universes WHERE UniverseName = 'Wizarding World')
),
(
    'Movie wiki page for The Avengers.', 
    'Marvel''s The Avengers', 
    'Movie', 
    2012, 
    'Superhero film featuring Earth''s mightiest heroes.', 
    (SELECT UniverseID FROM Universes WHERE UniverseName = 'Marvel Universe')
),
(
    'Book wiki page for The Hobbit.', 
    'The Hobbit', 
    'Book', 
    1937, 
    'Fantasy novel detailing Bilbo Baggins'' journey.', 
    (SELECT UniverseID FROM Universes WHERE UniverseName = 'Middle-earth')
);

-- Characters Data
INSERT INTO Characters (WikiPageBody, FullName, Alias, Species, Birthday, Origin, Gender, Occupation, UniverseID) VALUES
(
    'Character profile for Harry Potter.', 
    'Harry Potter', 
    'The Boy Who Lived', 
    'Human', 
    'July 31', 
    'Godric''s Hollow', 
    'Male', 
    'Student', 
    (SELECT UniverseID FROM Universes WHERE UniverseName = 'Wizarding World')
),
(
    'Character profile for Tony Stark.', 
    'Anthony Stark', 
    'Iron Man', 
    'Human', 
    'May 29', 
    'Long Island, NY', 
    'Male', 
    'Engineer / CEO', 
    (SELECT UniverseID FROM Universes WHERE UniverseName = 'Marvel Universe')
),
(
    'Character profile for Bilbo Baggins.', 
    'Bilbo Baggins', 
    'Burglar', 
    'Hobbit', 
    'September 22', 
    'Shire', 
    'Male', 
    'Adventurer', 
    (SELECT UniverseID FROM Universes WHERE UniverseName = 'Middle-earth')
);

-- CharacterAppearances Data
INSERT INTO CharacterAppearances (CharacterID, WorkID, IsFirstAppearance) VALUES
(
    (SELECT CharacterID FROM Characters WHERE FullName = 'Harry Potter'),
    (SELECT WorkID FROM Works WHERE Title = 'Harry Potter and the Sorcerer''s Stone'),
    TRUE
),
(
    (SELECT CharacterID FROM Characters WHERE FullName = 'Anthony Stark'),
    (SELECT WorkID FROM Works WHERE Title = 'Marvel''s The Avengers'),
    TRUE
),
(
    (SELECT CharacterID FROM Characters WHERE FullName = 'Bilbo Baggins'),
    (SELECT WorkID FROM Works WHERE Title = 'The Hobbit'),
    TRUE
);

-- WorkCreators Data
INSERT INTO WorkCreators (WorkID, CreatorID) VALUES
(
    (SELECT WorkID FROM Works WHERE Title = 'Harry Potter and the Sorcerer''s Stone'),
    (SELECT CreatorID FROM Creators WHERE FullName = 'J.K. Rowling')
),
(
    (SELECT WorkID FROM Works WHERE Title = 'Marvel''s The Avengers'),
    (SELECT CreatorID FROM Creators WHERE FullName = 'Stan Lee')
),
(
    (SELECT WorkID FROM Works WHERE Title = 'The Hobbit'),
    (SELECT CreatorID FROM Creators WHERE FullName = 'J.R.R. Tolkien')
);

SET FOREIGN_KEY_CHECKS = 1;
COMMIT;
