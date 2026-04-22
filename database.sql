CREATE DATABASE cdr_analysis_system;
USE cdr_analysis_system;

CREATE TABLE users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100) UNIQUE,
    password VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE networks (
    network_id INT AUTO_INCREMENT PRIMARY KEY,
    network_name VARCHAR(50) UNIQUE
);

INSERT INTO networks (network_name) VALUES
('Mobilink'),
('Zong'),
('Telenor'),
('Ufone');

CREATE TABLE uploaded_files (
    file_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    network_id INT,
    file_name VARCHAR(255),
    upload_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (user_id) REFERENCES users(user_id),
    FOREIGN KEY (network_id) REFERENCES networks(network_id)
);

CREATE TABLE cdr_records (
    record_id INT AUTO_INCREMENT PRIMARY KEY,
    file_id INT,

    phone_number VARCHAR(20),
    duration INT,
    cost FLOAT,

    call_date DATETIME,

    FOREIGN KEY (file_id) REFERENCES uploaded_files(file_id)
);

CREATE TABLE analysis_results (
    result_id INT AUTO_INCREMENT PRIMARY KEY,
    file_id INT,

    prediction FLOAT,
    coefficient FLOAT,
    intercept FLOAT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (file_id) REFERENCES uploaded_files(file_id)
);

CREATE TABLE call_summary (
    summary_id INT AUTO_INCREMENT PRIMARY KEY,
    file_id INT,

    total_calls INT,
    total_duration INT,
    total_cost FLOAT,

    FOREIGN KEY (file_id) REFERENCES uploaded_files(file_id)
);

CREATE INDEX idx_phone ON cdr_records(phone_number);
CREATE INDEX idx_network ON networks(network_name);