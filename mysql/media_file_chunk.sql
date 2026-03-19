/*
 Navicat Premium Data Transfer

 Source Server         : 1.229(Gz123456)
 Source Server Type    : MySQL
 Source Server Version : 80032
 Source Host           : 192.168.1.229:3306
 Source Schema         : ai_report

 Target Server Type    : MySQL
 Target Server Version : 80032
 File Encoding         : 65001

 Date: 24/04/2025 15:48:35
*/

SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

-- ----------------------------
-- Table structure for media_file_chunk
-- ----------------------------
DROP TABLE IF EXISTS `media_file_chunk`;
CREATE TABLE `media_file_chunk` (
  `id` int NOT NULL AUTO_INCREMENT,
  `media_id` int NOT NULL,
  `no` int NOT NULL DEFAULT '0',
  `content` longtext,
  `tag` varchar(10) NOT NULL,
  `json` longtext,
  `created_time` datetime DEFAULT NULL,
  `updated_time` datetime DEFAULT NULL ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=1622 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

SET FOREIGN_KEY_CHECKS = 1;
