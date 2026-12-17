USE `flixbus_db`;

DROP PROCEDURE IF EXISTS `sp_add_city`;

DELIMITER $$
CREATE DEFINER=`root`@`localhost` PROCEDURE `sp_add_city`(
    IN p_name VARCHAR(100),
    IN p_country VARCHAR(100)
)
BEGIN
    INSERT INTO cities (name, country)
    VALUES (p_name, p_country);
END$$
DELIMITER ;