USE `flixbus_db`;

DROP PROCEDURE IF EXISTS `sp_insert_noname_cities`;

DELIMITER $$
CREATE DEFINER=`root`@`localhost` PROCEDURE `sp_insert_noname_cities`(IN p_start_num INT)
BEGIN
    DECLARE v_i INT DEFAULT 1;
    DECLARE v_num INT;

    SET v_num = IFNULL(p_start_num, 1);

    WHILE v_i <= 10 DO
        INSERT INTO cities (name, country)
        VALUES (CONCAT('Noname', v_num), 'Unknown');

        SET v_i = v_i + 1;
        SET v_num = v_num + 1;
    END WHILE;
END$$
DELIMITER ;