-- Creates a simple application database with minimal schema
CREATE DATABASE IF NOT EXISTS applications_simple_db;
USE applications_simple_db;

CREATE TABLE IF NOT EXISTS applications (
    application_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    sourcing VARCHAR(150),
    amount DECIMAL(15,2),
    type VARCHAR(100),
    username VARCHAR(255),
    status VARCHAR(50) DEFAULT 'Under Review',
    submission_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);