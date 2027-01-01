CREATE TABLE students (id INTEGER, naam TEXT, score INTEGER);
INSERT INTO students VALUES (1, 'Meera', 90), (2, 'Aarav', 85);
SELECT naam, score FROM students WHERE score >= 85;
