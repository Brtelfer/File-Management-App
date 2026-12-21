CREATE DATABASE IF NOT EXISTS conversion_app;
USE conversion_app;

CREATE TABLE IF NOT EXISTS `media_type` (
    `type_id` int AUTO_INCREMENT PRIMARY KEY,
    `type_name` varchar(50) NOT NULL,
    `media_name` varchar(25) NULL
);

CREATE TABLE IF NOT EXISTS `media` (
    `media_id` int AUTO_INCREMENT PRIMARY KEY,
    `file_name` varchar(500) NOT NULL,
    `media_link` varchar(500) NULL,
    `type_id` int NOT NULL,
    `date_of_creation` datetime NOT NULL,
    `notes` text NULL,
    `stored_at` varchar(500),
    FOREIGN KEY (`type_id`) REFERENCES `media_type`(`type_id`)
);

CREATE TABLE IF NOT EXISTS `conversion` (
    `conversion_id` int AUTO_INCREMENT PRIMARY KEY,
    `media_id` int NOT NULL,
    `output_path` varchar(500) NOT NULL,
    `converted_at` datetime NOT NULL,
    `file_size_mb` decimal(10,3) NOT NULL,
    FOREIGN KEY (`media_id`) REFERENCES `media`(`media_id`)
);

ALTER TABLE conversion
  ADD CONSTRAINT chk_file_size_positive CHECK (file_size_mb > 0);

ALTER TABLE media_type
  ADD CONSTRAINT chk_type_name_not_empty CHECK (type_name <> '');

ALTER TABLE media
  ADD CONSTRAINT chk_file_name_not_empty CHECK (file_name <> '');
