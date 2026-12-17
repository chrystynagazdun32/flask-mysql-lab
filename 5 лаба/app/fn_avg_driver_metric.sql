USE `flixbus_db`;

DROP FUNCTION IF EXISTS `fn_avg_driver_metric`;

DELIMITER $$
CREATE DEFINER=`root`@`localhost` FUNCTION `fn_avg_driver_metric`() RETURNS decimal(10,2)
    READS SQL DATA
    DETERMINISTIC
BEGIN
    DECLARE v_avg DECIMAL(10, 2);
    SELECT AVG(id) INTO v_avg FROM drivers;
    RETURN IFNULL(v_avg, 0.00);
END$$
DELIMITER ;