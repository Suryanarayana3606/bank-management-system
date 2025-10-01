-- This is for bank_db.py

CREATE DATABASE bank_db;

USE bank_db;

CREATE TABLE accounts(
    account_no int primary key not null,
    name varchar(100) not null,
    pin varchar(4) not null,
    balance decimal(10,2) default 0.0
);


-- This is for bank_management_db.py


USE bank_db;

-- 1. Drop old accounts table (⚠️ only if this is a new project)
DROP TABLE IF EXISTS accounts;
DROP TABLE IF EXISTS users;

-- 2. Create users table (for login + role)
CREATE TABLE users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    pin VARCHAR(10) NOT NULL,
    role ENUM('user', 'admin') DEFAULT 'user'
);

-- 3. Create accounts table (linked to users)
CREATE TABLE accounts (
    account_no INT AUTO_INCREMENT PRIMARY KEY,
    balance DECIMAL(10,2) DEFAULT 0.00,
    user_id INT,
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);

-- 4. Insert one admin (for testing)
INSERT INTO users (username, pin, role)
VALUES ('Admin', '1234', 'admin');

select * from accounts;
select * from users;