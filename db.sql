CREATE DATABASE IF NOT EXISTS hospital_db;
USE hospital_db;

CREATE TABLE IF NOT EXISTS patients (
  id INT AUTO_INCREMENT PRIMARY KEY,
  patient_id VARCHAR(50) NOT NULL UNIQUE,
  name VARCHAR(200) NOT NULL,
  age INT,
  gender VARCHAR(20),
  address TEXT,
  contact VARCHAR(50),
  admission_date DATE,
  discharge_date DATE,
  status ENUM('admitted','discharged') DEFAULT 'admitted',
  notes TEXT,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Sample data
INSERT INTO patients (patient_id, name, age, gender, address, contact, admission_date, status)
VALUES ('P-1001','John Doe',35,'Male','123 Main St','9998887776','2025-12-01','admitted');
