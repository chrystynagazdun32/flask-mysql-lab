USE `flixbus_db`;

DROP PROCEDURE IF EXISTS `sp_split_cities_cursor`;

DELIMITER $$
CREATE DEFINER=`root`@`localhost` PROCEDURE `sp_split_cities_cursor`()
BEGIN
    DECLARE v_done INT DEFAULT 0;
    DECLARE v_id INT;
    DECLARE v_name VARCHAR(255);
    DECLARE v_country VARCHAR(255);
    DECLARE v_ts VARCHAR(32);
    DECLARE v_t1 VARCHAR(128);
    DECLARE v_t2 VARCHAR(128);

    DECLARE cur_cities CURSOR FOR
        SELECT id, name, country FROM cities;

    DECLARE CONTINUE HANDLER FOR NOT FOUND SET v_done = 1;

    SET v_ts = DATE_FORMAT(NOW(6), '%Y%m%d_%H%i%s_%f');
    SET v_t1 = CONCAT('cities_part1_', v_ts);
    SET v_t2 = CONCAT('cities_part2_', v_ts);

    SET @sql_create_1 = CONCAT('CREATE TABLE `', v_t1, '` LIKE `cities`');
    PREPARE stmt1 FROM @sql_create_1;
    EXECUTE stmt1;
    DEALLOCATE PREPARE stmt1;

    SET @sql_create_2 = CONCAT('CREATE TABLE `', v_t2, '` LIKE `cities`');
    PREPARE stmt2 FROM @sql_create_2;
    EXECUTE stmt2;
    DEALLOCATE PREPARE stmt2;

    OPEN cur_cities;

    read_loop: LOOP
        FETCH cur_cities INTO v_id, v_name, v_country;
        IF v_done = 1 THEN
            LEAVE read_loop;
        END IF;

        IF RAND() < 0.5 THEN
            SET @target_table = v_t1;
        ELSE
            SET @target_table = v_t2;
        END IF;

        SET @sql_ins = CONCAT(
            'INSERT INTO `', @target_table, '` (id, name, country) VALUES (?, ?, ?)'
        );
        SET @p_id = v_id;
        SET @p_name = v_name;
        SET @p_country = v_country;

        PREPARE stmt_ins FROM @sql_ins;
        EXECUTE stmt_ins USING @p_id, @p_name, @p_country;
        DEALLOCATE PREPARE stmt_ins;
    END LOOP;

    CLOSE cur_cities;

    SELECT v_t1 AS table_1, v_t2 AS table_2;
END$$
DELIMITER ;