CREATE DATABASE IF NOT EXISTS CTEDb;
USE CTEDb;

CREATE TABLE IF NOT EXISTS students (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(50) NOT NULL,
    age INT,
    major VARCHAR(50),
    status ENUM('Active', 'Inactive') NOT NULL DEFAULT 'Active'
);

INSERT INTO students (id, name, age, major, status) VALUES
(11, 'Joshua', 19, 'IT', 'Active'),
(1, 'Hset', 20, 'IT', 'Active'),
(3, 'Wai Phyo', 21, 'Business', 'Inactive'),
(4, 'Blute', 25, 'Science', 'Inactive'),
(5, 'Kyaw Zin', 17, 'Education', 'Active');

WITH age_status AS (
  SELECT *
  FROM students
  WHERE age >= 20
    AND status = 'Active'
)
SELECT id, name, age, major, status
FROM age_status;


CREATE TABLE IF NOT EXISTS courses (
    course_id INT PRIMARY KEY AUTO_INCREMENT,
    course_name VARCHAR(100) NOT NULL,
    credits INT NOT NULL
);

INSERT INTO courses (course_name, credits) VALUES
('Database Systems', 2),
('Operating Systems', 3),
('Web Development', 3),
('Introduction to Programming', 1),
('Computer Networks', 3),
('Algorithms', 2),
('Data Structures', 3);

WITH credit_courses AS(
    SELECT * FROM courses
    WHERE credits = 2
)SELECT course_id, course_name 
FROM credit_courses;


WITH above_age AS (
    SELECT * FROM students s WHERE s.age > 20
), names_a AS(
    SELECT * FROM above_age
    WHERE name LIKE 'w%'
)SELECT * FROM names_a

