CREATE TABLE trip_incidents (
    id INT AUTO_INCREMENT PRIMARY KEY,
    trip_id INT NOT NULL,
    incident_type VARCHAR(50) NOT NULL,
    description VARCHAR(255),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

DELIMITER $$

CREATE TRIGGER trg_trip_incidents_bi
BEFORE INSERT ON trip_incidents
FOR EACH ROW
BEGIN
    IF NOT EXISTS (SELECT 1 FROM trips WHERE id = NEW.trip_id) THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Помилка: вказаний trip_id не існує у таблиці trips';
    END IF;
END $$

CREATE TRIGGER trg_trip_incidents_bu
BEFORE UPDATE ON trip_incidents
FOR EACH ROW
BEGIN
    IF NOT EXISTS (SELECT 1 FROM trips WHERE id = NEW.trip_id) THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Помилка: вказаний trip_id не існує у таблиці trips';
    END IF;
END $$

DELIMITER ;