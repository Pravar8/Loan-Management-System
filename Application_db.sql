-- Creates a dedicated database for loan applications and the table schema
CREATE DATABASE IF NOT EXISTS application_db;
USE application_db;

CREATE TABLE IF NOT EXISTS loan_applications (
    application_id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(255),
    sourcing_type VARCHAR(100),
    loan_amount DECIMAL(15, 2),
    tenure VARCHAR(100),
    loan_type VARCHAR(100),
    roi VARCHAR(50),
    branch VARCHAR(100),
    processing_fees DECIMAL(15, 2),
    status VARCHAR(50) DEFAULT 'Under Review',
    submission_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);