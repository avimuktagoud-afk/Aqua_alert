-- AquaAlert Hyderabad Database Setup
-- Run this in MySQL before starting the app

CREATE DATABASE IF NOT EXISTS aquaalert_db;
USE aquaalert_db;

CREATE TABLE IF NOT EXISTS complaints (
    id           INT AUTO_INCREMENT PRIMARY KEY,
    complaint_id VARCHAR(10) UNIQUE NOT NULL,
    name         VARCHAR(100) NOT NULL,
    phone        VARCHAR(15),
    ward         VARCHAR(100) NOT NULL,
    area         VARCHAR(150) NOT NULL,
    issue_type   VARCHAR(100) NOT NULL,
    details      TEXT,
    status       ENUM('Received','Assigned','In Progress','Resolved') DEFAULT 'Received',
    created_at   DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Sample data to see the dashboard in action
INSERT INTO complaints (complaint_id, name, phone, ward, area, issue_type, details, status, created_at) VALUES
('A1B2C3D4', 'Ramesh Kumar',   '9876543210', 'Kukatpally',     'KPHB Colony Phase 3',  'No Supply',        'No water for 3 days',             'Received',    NOW() - INTERVAL 2 DAY),
('E5F6G7H8', 'Sunita Reddy',   '9123456780', 'Secunderabad',   'Marredpally Main Road','Low Pressure',     'Very low pressure in mornings',   'Assigned',    NOW() - INTERVAL 1 DAY),
('I9J0K1L2', 'Venkat Rao',     '9988776655', 'LB Nagar',       'Saroornagar Colony',   'Contaminated',     'Muddy/brown water from tap',      'In Progress', NOW() - INTERVAL 3 DAY),
('M3N4O5P6', 'Priya Sharma',   '9000011112', 'Kukatpally',     'Nizampet X Roads',     'Pipeline Leakage', 'Big leak near main road',         'Resolved',    NOW() - INTERVAL 5 DAY),
('Q7R8S9T0', 'Anil Gupta',     '9111122223', 'Ameerpet',       'SR Nagar',             'No Supply',        'Supply stopped since yesterday',  'Received',    NOW() - INTERVAL 1 DAY),
('U1V2W3X4', 'Lakshmi Devi',   '9222233334', 'Mehdipatnam',    'Tolichowki',           'No Supply',        'No morning supply this week',     'Resolved',    NOW() - INTERVAL 7 DAY),
('Y5Z6A7B8', 'Suresh Babu',    '9333344445', 'Secunderabad',   'Trimulgherry',         'Low Pressure',     'Pressure drops every evening',    'Received',    NOW() - INTERVAL 1 DAY),
('C9D0E1F2', 'Meena Iyer',     '9444455556', 'Gachibowli',     'Nanakramguda',         'Contaminated',     'Foul smell from water',           'In Progress', NOW() - INTERVAL 4 DAY),
('G3H4I5J6', 'Ravi Teja',      '9555566667', 'LB Nagar',       'Vanasthalipuram',      'Pipeline Leakage', 'Leaking pipe in colony lane 4',   'Assigned',    NOW() - INTERVAL 2 DAY),
('K7L8M9N0', 'Fatima Begum',   '9666677778', 'Mehdipatnam',    'Rethibowli',           'No Supply',        'Water not supplied for 4 days',   'Received',    NOW() - INTERVAL 1 DAY);
