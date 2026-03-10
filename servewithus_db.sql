-- Create the database
CREATE DATABASE serve_with_us;
USE serve_with_us;

-- Table 1: volunteer
CREATE TABLE volunteer (
  volunteer_id INT NOT NULL PRIMARY KEY AUTO_INCREMENT,
  name VARCHAR(50) NOT NULL,
  email VARCHAR(100) NOT NULL UNIQUE,
  phone_number VARCHAR(15) NOT NULL UNIQUE,
  dob DATE NOT NULL,
  gender VARCHAR(10) NOT NULL,
  occupation VARCHAR(50) NOT NULL,
  district VARCHAR(50) NOT NULL,
  password VARCHAR(100) NOT NULL,
  event_count INT NOT NULL,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- Table 2: organizer
CREATE TABLE organizer (
  organizer_id INT NOT NULL PRIMARY KEY AUTO_INCREMENT,
  organisation VARCHAR(100) NOT NULL,
  email_id VARCHAR(100) NOT NULL UNIQUE,
  phone_number VARCHAR(15) NOT NULL UNIQUE,
  password VARCHAR(100) NOT NULL,
  event_count INT NOT NULL,
  description VARCHAR(250) NOT NULL,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- Table 3: events
CREATE TABLE events (
  event_id INT NOT NULL UNIQUE AUTO_INCREMENT,
  organizer_id INT NOT NULL,
  event_name VARCHAR(100) NOT NULL,
  place VARCHAR(100) NOT NULL,
  event_date DATE NOT NULL,
  duration_days INT NOT NULL,
  volunteer_count INT NOT NULL,
  description VARCHAR(250) NOT NULL,
  PRIMARY KEY (place, event_date),
  FOREIGN KEY (organizer_id) REFERENCES organizer(organizer_id) ON DELETE CASCADE,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- Table 4: event_volunteer
CREATE TABLE event_volunteer (
  event_id INT NOT NULL,
  volunteer_id INT NOT NULL,
  PRIMARY KEY (event_id, volunteer_id),
  FOREIGN KEY (event_id) REFERENCES events(event_id) ON DELETE CASCADE,
  FOREIGN KEY (volunteer_id) REFERENCES volunteer(volunteer_id) ON DELETE CASCADE
);

