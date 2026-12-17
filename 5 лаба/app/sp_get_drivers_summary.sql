USE `flixbus_db`;

DROP PROCEDURE IF EXISTS `sp_get_drivers_summary`;

DELIMITER $$
CREATE DEFINER=`root`@`localhost` PROCEDURE `sp_get_drivers_summary`()
BEGIN
    SELECT
        COUNT(*) AS total_drivers,
        MIN(id) AS min_driver_id,
        MAX(id) AS max_driver_id,
        fn_avg_driver_metric() AS avg_driver_id
    FROM drivers;
END$$
DELIMITER ;