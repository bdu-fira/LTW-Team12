-- MySQL dump 10.13  Distrib 8.0.46, for Win64 (x86_64)
--
-- Host: localhost    Database: toolshop_db
-- ------------------------------------------------------
-- Server version	8.0.46

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Current Database: `toolshop_db`
--

/*!40000 DROP DATABASE IF EXISTS `toolshop_db`*/;

CREATE DATABASE /*!32312 IF NOT EXISTS*/ `toolshop_db` /*!40100 DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci */ /*!80016 DEFAULT ENCRYPTION='N' */;

USE `toolshop_db`;

--
-- Table structure for table `auth_group`
--

DROP TABLE IF EXISTS `auth_group`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `auth_group` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(150) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `name` (`name`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `auth_group`
--

LOCK TABLES `auth_group` WRITE;
/*!40000 ALTER TABLE `auth_group` DISABLE KEYS */;
/*!40000 ALTER TABLE `auth_group` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `auth_group_permissions`
--

DROP TABLE IF EXISTS `auth_group_permissions`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `auth_group_permissions` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `group_id` int NOT NULL,
  `permission_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_group_permissions_group_id_permission_id_0cd325b0_uniq` (`group_id`,`permission_id`),
  KEY `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` (`permission_id`),
  CONSTRAINT `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  CONSTRAINT `auth_group_permissions_group_id_b120cbf9_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `auth_group_permissions`
--

LOCK TABLES `auth_group_permissions` WRITE;
/*!40000 ALTER TABLE `auth_group_permissions` DISABLE KEYS */;
/*!40000 ALTER TABLE `auth_group_permissions` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `auth_permission`
--

DROP TABLE IF EXISTS `auth_permission`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `auth_permission` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `content_type_id` int NOT NULL,
  `codename` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_permission_content_type_id_codename_01ab375a_uniq` (`content_type_id`,`codename`),
  CONSTRAINT `auth_permission_content_type_id_2f476e4b_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=97 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `auth_permission`
--

LOCK TABLES `auth_permission` WRITE;
/*!40000 ALTER TABLE `auth_permission` DISABLE KEYS */;
INSERT INTO `auth_permission` VALUES (1,'Can add log entry',1,'add_logentry'),(2,'Can change log entry',1,'change_logentry'),(3,'Can delete log entry',1,'delete_logentry'),(4,'Can view log entry',1,'view_logentry'),(5,'Can add permission',3,'add_permission'),(6,'Can change permission',3,'change_permission'),(7,'Can delete permission',3,'delete_permission'),(8,'Can view permission',3,'view_permission'),(9,'Can add group',2,'add_group'),(10,'Can change group',2,'change_group'),(11,'Can delete group',2,'delete_group'),(12,'Can view group',2,'view_group'),(13,'Can add user',4,'add_user'),(14,'Can change user',4,'change_user'),(15,'Can delete user',4,'delete_user'),(16,'Can view user',4,'view_user'),(17,'Can add content type',5,'add_contenttype'),(18,'Can change content type',5,'change_contenttype'),(19,'Can delete content type',5,'delete_contenttype'),(20,'Can view content type',5,'view_contenttype'),(21,'Can add session',6,'add_session'),(22,'Can change session',6,'change_session'),(23,'Can delete session',6,'delete_session'),(24,'Can view session',6,'view_session'),(25,'Can add Token',7,'add_token'),(26,'Can change Token',7,'change_token'),(27,'Can delete Token',7,'delete_token'),(28,'Can view Token',7,'view_token'),(29,'Can add Token',8,'add_tokenproxy'),(30,'Can change Token',8,'change_tokenproxy'),(31,'Can delete Token',8,'delete_tokenproxy'),(32,'Can view Token',8,'view_tokenproxy'),(33,'Can add order',10,'add_order'),(34,'Can change order',10,'change_order'),(35,'Can delete order',10,'delete_order'),(36,'Can view order',10,'view_order'),(37,'Can add product',12,'add_product'),(38,'Can change product',12,'change_product'),(39,'Can delete product',12,'delete_product'),(40,'Can view product',12,'view_product'),(41,'Can add order item',11,'add_orderitem'),(42,'Can change order item',11,'change_orderitem'),(43,'Can delete order item',11,'delete_orderitem'),(44,'Can view order item',11,'view_orderitem'),(45,'Can add cart item',9,'add_cartitem'),(46,'Can change cart item',9,'change_cartitem'),(47,'Can delete cart item',9,'delete_cartitem'),(48,'Can view cart item',9,'view_cartitem'),(49,'Can add banned user',13,'add_banneduser'),(50,'Can change banned user',13,'change_banneduser'),(51,'Can delete banned user',13,'delete_banneduser'),(52,'Can view banned user',13,'view_banneduser'),(53,'Can add coupon',14,'add_coupon'),(54,'Can change coupon',14,'change_coupon'),(55,'Can delete coupon',14,'delete_coupon'),(56,'Can view coupon',14,'view_coupon'),(57,'Can add review',15,'add_review'),(58,'Can change review',15,'change_review'),(59,'Can delete review',15,'delete_review'),(60,'Can view review',15,'view_review'),(61,'Can add redeem item',16,'add_redeemitem'),(62,'Can change redeem item',16,'change_redeemitem'),(63,'Can delete redeem item',16,'delete_redeemitem'),(64,'Can view redeem item',16,'view_redeemitem'),(65,'Can add user profile',18,'add_userprofile'),(66,'Can change user profile',18,'change_userprofile'),(67,'Can delete user profile',18,'delete_userprofile'),(68,'Can view user profile',18,'view_userprofile'),(69,'Can add spin prize',17,'add_spinprize'),(70,'Can change spin prize',17,'change_spinprize'),(71,'Can delete spin prize',17,'delete_spinprize'),(72,'Can view spin prize',17,'view_spinprize'),(73,'Can add spin history',19,'add_spinhistory'),(74,'Can change spin history',19,'change_spinhistory'),(75,'Can delete spin history',19,'delete_spinhistory'),(76,'Can view spin history',19,'view_spinhistory'),(77,'Can add promotion',20,'add_promotion'),(78,'Can change promotion',20,'change_promotion'),(79,'Can delete promotion',20,'delete_promotion'),(80,'Can view promotion',20,'view_promotion'),(81,'Can add Cấu hình Shop',21,'add_shopconfig'),(82,'Can change Cấu hình Shop',21,'change_shopconfig'),(83,'Can delete Cấu hình Shop',21,'delete_shopconfig'),(84,'Can view Cấu hình Shop',21,'view_shopconfig'),(85,'Can add seller profile',23,'add_sellerprofile'),(86,'Can change seller profile',23,'change_sellerprofile'),(87,'Can delete seller profile',23,'delete_sellerprofile'),(88,'Can view seller profile',23,'view_sellerprofile'),(89,'Can add seller coupon',22,'add_sellercoupon'),(90,'Can change seller coupon',22,'change_sellercoupon'),(91,'Can delete seller coupon',22,'delete_sellercoupon'),(92,'Can view seller coupon',22,'view_sellercoupon'),(93,'Can add chat message',24,'add_chatmessage'),(94,'Can change chat message',24,'change_chatmessage'),(95,'Can delete chat message',24,'delete_chatmessage'),(96,'Can view chat message',24,'view_chatmessage');
/*!40000 ALTER TABLE `auth_permission` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `auth_user`
--

DROP TABLE IF EXISTS `auth_user`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `auth_user` (
  `id` int NOT NULL AUTO_INCREMENT,
  `password` varchar(128) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `last_login` datetime(6) DEFAULT NULL,
  `is_superuser` tinyint(1) NOT NULL,
  `username` varchar(150) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `first_name` varchar(150) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `last_name` varchar(150) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `email` varchar(254) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `is_staff` tinyint(1) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `date_joined` datetime(6) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`)
) ENGINE=InnoDB AUTO_INCREMENT=15 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `auth_user`
--

LOCK TABLES `auth_user` WRITE;
/*!40000 ALTER TABLE `auth_user` DISABLE KEYS */;
INSERT INTO `auth_user` VALUES (1,'pbkdf2_sha256$1200000$O1uumu28t4Pg99u8Moo6da$CMQYkuIUCOsxko6E2u8AfYR/jjmdBir4r52KaXPbnRQ=',NULL,0,'DORO10','','','ddnguyenhieuz9999@gmail.com',0,0,'2026-04-06 18:50:30.165280'),(2,'pbkdf2_sha256$1200000$JKwa3FxnWWbeOrdN6mpkDv$nhg+iwNanU7p0xGzqItL6u6szbok2/w+mu6SH/RFBG4=','2026-05-01 03:02:45.097063',1,'admin','','','admin@toolshop.com',1,1,'2026-05-01 03:02:08.146155'),(3,'pbkdf2_sha256$1200000$srQ4s6ziIJMN2uzl7HVO6U$vz+wFCA6bB+w3aLbJXBOaSKetvcN0GIF9LRIsalCxsM=',NULL,0,'testuser123','','','test@example.com',0,0,'2026-05-01 03:11:33.532533'),(4,'pbkdf2_sha256$1200000$A9DAojGCkzSdCjgnJEAJiV$OGL7K5uGj7/WBQOkgEUf7o9tuUXjQzdJ+Aj9elzwtJs=',NULL,0,'DORO8','','','ddminhnguoi8989@gmail.com',0,1,'2026-05-01 03:39:30.157147'),(5,'pbkdf2_sha256$1200000$Ku7vBRkenuaUJMHeCGiNt7$ZURYerXxUf9oyNpnvDv6bzg/Iy7/f5su5vo7guYkp0o=',NULL,0,'reii','','','24050019@student.bdu.edu.vn',0,1,'2026-05-01 04:11:10.809703'),(6,'pbkdf2_sha256$1200000$jMDcsAO5bLAaf489ZZj1S5$im4DxSnwmyHAP+Ri0QSbSO0hIsGSwHei0DMlt7K2FC8=',NULL,0,'reycubu','','','ddrey',1,1,'2026-05-01 07:12:53.623137'),(7,'pbkdf2_sha256$1200000$CJPq3b7FORjII570EfXAaP$h8trDsitfvlKmqHRG36qjRnCddQ6PmTQw+rH4WT2/1E=',NULL,0,'pho','','','dd',1,1,'2026-05-01 07:15:41.685698'),(8,'pbkdf2_sha256$1200000$s5SblPIbJPeqBmS49khAVR$K31dLDhZRThYvZhG/SeXfIDL4ZZ8fE6EtrXi2DUJ0A0=',NULL,0,'DORO9','','','ddnguyenhieuz@gmail.com',0,0,'2026-05-02 14:03:48.991304'),(9,'pbkdf2_sha256$1200000$RvyOcHs26BL3VE3Rr6M0cO$GKuGJ/en9d2tfKVpDHdu12bfmXiwYyPsVxoGtnElCgY=',NULL,0,'rei','','','24050019@gmail.com',0,0,'2026-05-02 14:24:20.466232'),(10,'pbkdf2_sha256$1200000$xVguGad4U87hQ1JAwWOI0y$ugaGP5BtAWE1ay7c4eOhoKpgZ5r5Xfdubrw7TTs0zSI=',NULL,0,'momo','','','ddnguyenhieuz9999@gmail.com',0,1,'2026-05-04 00:28:29.494658'),(11,'pbkdf2_sha256$1200000$nguJHJpYd44VlQxLhxs89C$/77Z261M2SQU+foCx+IkzbmwZU9XKD4GwrGoobes/hk=',NULL,0,'thanhkha124','','','khathanh1999@gmail.com',0,1,'2026-05-04 00:43:59.016067'),(12,'pbkdf2_sha256$1200000$yLIw6WhporRGpLZNenRUDn$lBU0JDh92AO4JKRQff5b4w08UfCwuY6HbIdcOLSlZls=',NULL,0,'hau','','','ddnguyenhieuz9999@gmail.com',0,1,'2026-05-04 00:50:26.151920'),(13,'pbkdf2_sha256$1200000$tg0sBtnZoiukUKig6yI7X4$EjyL6E9ErGl9uNrfEGznvRWXmJtYYHAKMVXHBz/uCe4=',NULL,0,'momo8','','','ddminhnguoi8989@gmail.com',0,1,'2026-05-09 07:06:55.462055'),(14,'pbkdf2_sha256$1200000$Jv7CXtJCXKo99H2Xp9yzy3$a70MvyA76mAazFEM2A50RAK4/E6ujIy/4F0dRQA04Rs=',NULL,0,'seller123','','','seller123@gmail.com',0,1,'2026-05-09 08:19:40.944652');
/*!40000 ALTER TABLE `auth_user` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `auth_user_groups`
--

DROP TABLE IF EXISTS `auth_user_groups`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `auth_user_groups` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `group_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_user_groups_user_id_group_id_94350c0c_uniq` (`user_id`,`group_id`),
  KEY `auth_user_groups_group_id_97559544_fk_auth_group_id` (`group_id`),
  CONSTRAINT `auth_user_groups_group_id_97559544_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`),
  CONSTRAINT `auth_user_groups_user_id_6a12ed8b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `auth_user_groups`
--

LOCK TABLES `auth_user_groups` WRITE;
/*!40000 ALTER TABLE `auth_user_groups` DISABLE KEYS */;
/*!40000 ALTER TABLE `auth_user_groups` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `auth_user_user_permissions`
--

DROP TABLE IF EXISTS `auth_user_user_permissions`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `auth_user_user_permissions` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `permission_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_user_user_permissions_user_id_permission_id_14a6b632_uniq` (`user_id`,`permission_id`),
  KEY `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` (`permission_id`),
  CONSTRAINT `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  CONSTRAINT `auth_user_user_permissions_user_id_a95ead1b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `auth_user_user_permissions`
--

LOCK TABLES `auth_user_user_permissions` WRITE;
/*!40000 ALTER TABLE `auth_user_user_permissions` DISABLE KEYS */;
/*!40000 ALTER TABLE `auth_user_user_permissions` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `authtoken_token`
--

DROP TABLE IF EXISTS `authtoken_token`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `authtoken_token` (
  `key` varchar(40) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `created` datetime(6) NOT NULL,
  `user_id` int NOT NULL,
  PRIMARY KEY (`key`),
  UNIQUE KEY `user_id` (`user_id`),
  CONSTRAINT `authtoken_token_user_id_35299eff_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `authtoken_token`
--

LOCK TABLES `authtoken_token` WRITE;
/*!40000 ALTER TABLE `authtoken_token` DISABLE KEYS */;
INSERT INTO `authtoken_token` VALUES ('1c061c9ff3c67809e9b809b2e11c6b6a88f0bcf0','2026-05-02 14:03:49.607140',8),('2dfeb2dd3e99bbb16b76f447a516b749f7e86a8e','2026-05-04 00:28:31.034349',10),('3e4ecd15d7a532668c1661067dc7700f080de7ae','2026-05-04 00:50:27.734566',12),('3fca95682dba9194a99fc0c85a3366ce3e27f83c','2026-05-01 07:55:42.808023',7),('42936d54b3e11dd2f3db833d09eb4fd35c6f3628','2026-05-01 03:45:55.494080',2),('5a3c3dc1f798b139fe9a124b25e0486ee27d2f1e','2026-05-01 03:39:30.785168',4),('5eda772f736a6c0182625955739ffd6ca8b165e0','2026-05-09 08:19:41.752685',14),('69fe11ac5400f9fbfee533b61ecb2ef469d9fd32','2026-05-01 03:11:34.011950',3),('b4114e0cfe402b7667f2c304db80555d846e069c','2026-05-01 04:11:11.189579',5),('be175dcf184b6d0e965d0a5bf1b6405cd10c648f','2026-05-04 00:44:00.537661',11),('d233031a711540975607e26380fc11b7f4ab37a3','2026-05-01 07:13:34.768294',6),('d39436b766e5fd2d1460a5b93606aca73f244de6','2026-05-02 14:24:20.841648',9),('f510a3f392abf97672bf8a53e053054a235d7921','2026-04-06 18:50:31.854548',1),('f541169b8cd4b30a4dfc4bf76785949264c9eeaf','2026-05-09 07:06:56.166008',13);
/*!40000 ALTER TABLE `authtoken_token` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `django_admin_log`
--

DROP TABLE IF EXISTS `django_admin_log`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `django_admin_log` (
  `id` int NOT NULL AUTO_INCREMENT,
  `action_time` datetime(6) NOT NULL,
  `object_id` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci,
  `object_repr` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `action_flag` smallint unsigned NOT NULL,
  `change_message` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `content_type_id` int DEFAULT NULL,
  `user_id` int NOT NULL,
  PRIMARY KEY (`id`),
  KEY `django_admin_log_content_type_id_c4bce8eb_fk_django_co` (`content_type_id`),
  KEY `django_admin_log_user_id_c564eba6_fk_auth_user_id` (`user_id`),
  CONSTRAINT `django_admin_log_content_type_id_c4bce8eb_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`),
  CONSTRAINT `django_admin_log_user_id_c564eba6_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`),
  CONSTRAINT `django_admin_log_chk_1` CHECK ((`action_flag` >= 0))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `django_admin_log`
--

LOCK TABLES `django_admin_log` WRITE;
/*!40000 ALTER TABLE `django_admin_log` DISABLE KEYS */;
/*!40000 ALTER TABLE `django_admin_log` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `django_content_type`
--

DROP TABLE IF EXISTS `django_content_type`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `django_content_type` (
  `id` int NOT NULL AUTO_INCREMENT,
  `app_label` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `model` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `django_content_type_app_label_model_76bd3d3b_uniq` (`app_label`,`model`)
) ENGINE=InnoDB AUTO_INCREMENT=25 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `django_content_type`
--

LOCK TABLES `django_content_type` WRITE;
/*!40000 ALTER TABLE `django_content_type` DISABLE KEYS */;
INSERT INTO `django_content_type` VALUES (1,'admin','logentry'),(2,'auth','group'),(3,'auth','permission'),(4,'auth','user'),(7,'authtoken','token'),(8,'authtoken','tokenproxy'),(5,'contenttypes','contenttype'),(6,'sessions','session'),(13,'shop','banneduser'),(9,'shop','cartitem'),(24,'shop','chatmessage'),(14,'shop','coupon'),(10,'shop','order'),(11,'shop','orderitem'),(12,'shop','product'),(20,'shop','promotion'),(16,'shop','redeemitem'),(15,'shop','review'),(22,'shop','sellercoupon'),(23,'shop','sellerprofile'),(21,'shop','shopconfig'),(19,'shop','spinhistory'),(17,'shop','spinprize'),(18,'shop','userprofile');
/*!40000 ALTER TABLE `django_content_type` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `django_migrations`
--

DROP TABLE IF EXISTS `django_migrations`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `django_migrations` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `app` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `name` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `applied` datetime(6) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=33 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `django_migrations`
--

LOCK TABLES `django_migrations` WRITE;
/*!40000 ALTER TABLE `django_migrations` DISABLE KEYS */;
INSERT INTO `django_migrations` VALUES (1,'contenttypes','0001_initial','2026-04-06 02:58:05.447521'),(2,'auth','0001_initial','2026-04-06 02:58:06.999834'),(3,'admin','0001_initial','2026-04-06 02:58:07.398743'),(4,'admin','0002_logentry_remove_auto_add','2026-04-06 02:58:07.419259'),(5,'admin','0003_logentry_add_action_flag_choices','2026-04-06 02:58:07.441551'),(6,'contenttypes','0002_remove_content_type_name','2026-04-06 02:58:07.820386'),(7,'auth','0002_alter_permission_name_max_length','2026-04-06 02:58:08.015056'),(8,'auth','0003_alter_user_email_max_length','2026-04-06 02:58:08.091872'),(9,'auth','0004_alter_user_username_opts','2026-04-06 02:58:08.115041'),(10,'auth','0005_alter_user_last_login_null','2026-04-06 02:58:08.283405'),(11,'auth','0006_require_contenttypes_0002','2026-04-06 02:58:08.297756'),(12,'auth','0007_alter_validators_add_error_messages','2026-04-06 02:58:08.321594'),(13,'auth','0008_alter_user_username_max_length','2026-04-06 02:58:08.528063'),(14,'auth','0009_alter_user_last_name_max_length','2026-04-06 02:58:08.779093'),(15,'auth','0010_alter_group_name_max_length','2026-04-06 02:58:08.832626'),(16,'auth','0011_update_proxy_permissions','2026-04-06 02:58:08.854148'),(17,'auth','0012_alter_user_first_name_max_length','2026-04-06 02:58:09.021552'),(18,'authtoken','0001_initial','2026-04-06 02:58:09.257482'),(19,'authtoken','0002_auto_20160226_1747','2026-04-06 02:58:09.319851'),(20,'authtoken','0003_tokenproxy','2026-04-06 02:58:09.322155'),(21,'authtoken','0004_alter_tokenproxy_options','2026-04-06 02:58:09.340568'),(22,'sessions','0001_initial','2026-04-06 02:58:09.433963'),(23,'shop','0001_initial','2026-04-06 02:58:10.271508'),(24,'shop','0002_alter_cartitem_id_alter_order_id_alter_orderitem_id_and_more','2026-04-06 02:58:12.312293'),(25,'shop','0003_order_note_order_status_product_category_and_more','2026-05-01 03:42:02.085860'),(26,'shop','0004_redeemitem_spinprize_userprofile','2026-05-01 05:44:19.970665'),(27,'shop','0005_spinhistory','2026-05-01 06:24:45.373304'),(28,'shop','0006_promotion_spinprize_target_tier','2026-05-02 13:09:29.978773'),(29,'shop','0007_shopconfig','2026-05-02 13:15:54.060011'),(30,'shop','0008_userprofile_avatar_userprofile_default_address','2026-05-04 02:40:02.681561'),(31,'shop','0009_review_reply_sellerprofile_sellercoupon_and_more','2026-05-04 03:13:59.148147'),(32,'shop','0010_chatmessage','2026-05-09 06:25:53.505930');
/*!40000 ALTER TABLE `django_migrations` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `django_session`
--

DROP TABLE IF EXISTS `django_session`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `django_session` (
  `session_key` varchar(40) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `session_data` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `expire_date` datetime(6) NOT NULL,
  PRIMARY KEY (`session_key`),
  KEY `django_session_expire_date_a5c62663` (`expire_date`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `django_session`
--

LOCK TABLES `django_session` WRITE;
/*!40000 ALTER TABLE `django_session` DISABLE KEYS */;
INSERT INTO `django_session` VALUES ('xez4lhr67846cy5d5s4aa0nmd1o4bu17','.eJxVjMsOwiAQRf-FtSE8OgIu3fcbmmEGpGogKe3K-O_apAvd3nPOfYkJt7VMW0_LNLO4CCNOv1tEeqS6A75jvTVJra7LHOWuyIN2OTZOz-vh_h0U7OVbExlmw14HB9pCUPocHHmK6DQGm-OAzBnA-OAM-KQGTy5HC6QTGBXE-wPc4jeD:1wIe9N:llKOkx5zrGHj1WKjJ-7cwkAEvI9pu-eIY8PgdDlUZqY','2026-05-15 03:02:45.102124');
/*!40000 ALTER TABLE `django_session` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `shop_banneduser`
--

DROP TABLE IF EXISTS `shop_banneduser`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `shop_banneduser` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `reason` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `banned_at` datetime(6) NOT NULL,
  `banned_by_id` int DEFAULT NULL,
  `user_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `user_id` (`user_id`),
  KEY `shop_banneduser_banned_by_id_834a5947_fk_auth_user_id` (`banned_by_id`),
  CONSTRAINT `shop_banneduser_banned_by_id_834a5947_fk_auth_user_id` FOREIGN KEY (`banned_by_id`) REFERENCES `auth_user` (`id`),
  CONSTRAINT `shop_banneduser_user_id_9aebbcee_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `shop_banneduser`
--

LOCK TABLES `shop_banneduser` WRITE;
/*!40000 ALTER TABLE `shop_banneduser` DISABLE KEYS */;
INSERT INTO `shop_banneduser` VALUES (1,'Vi phạm quy định','2026-05-01 06:03:26.657308',2,1),(2,'Vi phạm quy định','2026-05-01 07:16:23.283668',2,3),(3,'Vi phạm quy định','2026-05-02 14:45:47.234817',2,8),(4,'Vi phạm quy định','2026-05-02 14:45:51.533511',2,9);
/*!40000 ALTER TABLE `shop_banneduser` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `shop_cartitem`
--

DROP TABLE IF EXISTS `shop_cartitem`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `shop_cartitem` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `quantity` int unsigned NOT NULL,
  `session_id` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `product_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `shop_cartitem_session_id_e6d4301c` (`session_id`),
  KEY `shop_cartitem_product_id_09e4b7dd_fk` (`product_id`),
  CONSTRAINT `shop_cartitem_product_id_09e4b7dd_fk` FOREIGN KEY (`product_id`) REFERENCES `shop_product` (`id`),
  CONSTRAINT `shop_cartitem_chk_1` CHECK ((`quantity` >= 0))
) ENGINE=InnoDB AUTO_INCREMENT=43 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `shop_cartitem`
--

LOCK TABLES `shop_cartitem` WRITE;
/*!40000 ALTER TABLE `shop_cartitem` DISABLE KEYS */;
INSERT INTO `shop_cartitem` VALUES (2,1,'session_1775501498778',2),(8,1,'session_1777615951208',4),(9,1,'session_1776598984553',2),(10,1,'session_1777619068259',2),(21,1,'session_1776598984553',1),(28,1,'session_1777858080382',3),(33,1,'session_1777854531177',2),(34,1,'session_1778331211356',1),(35,1,'session_1778331211356',3),(39,1,'session_1777826154857',2),(40,1,'session_1777826154857',1),(41,1,'session_1777826154857',5),(42,1,'session_1777826154857',6);
/*!40000 ALTER TABLE `shop_cartitem` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `shop_chatmessage`
--

DROP TABLE IF EXISTS `shop_chatmessage`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `shop_chatmessage` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `sender_is_admin` tinyint(1) NOT NULL,
  `message` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `is_read` tinyint(1) NOT NULL,
  `seller_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `shop_chatmessage_seller_id_02aba77a_fk_shop_sellerprofile_id` (`seller_id`),
  CONSTRAINT `shop_chatmessage_seller_id_02aba77a_fk_shop_sellerprofile_id` FOREIGN KEY (`seller_id`) REFERENCES `shop_sellerprofile` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `shop_chatmessage`
--

LOCK TABLES `shop_chatmessage` WRITE;
/*!40000 ALTER TABLE `shop_chatmessage` DISABLE KEYS */;
INSERT INTO `shop_chatmessage` VALUES (1,0,'alo','2026-05-09 07:51:27.742567',1,2);
/*!40000 ALTER TABLE `shop_chatmessage` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `shop_coupon`
--

DROP TABLE IF EXISTS `shop_coupon`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `shop_coupon` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `code` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  `discount_percent` int NOT NULL,
  `max_uses` int NOT NULL,
  `used_count` int NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `expires_at` datetime(6) DEFAULT NULL,
  `created_at` datetime(6) NOT NULL,
  `assigned_user_id` int DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `code` (`code`),
  KEY `shop_coupon_assigned_user_id_eb786b2b_fk_auth_user_id` (`assigned_user_id`),
  CONSTRAINT `shop_coupon_assigned_user_id_eb786b2b_fk_auth_user_id` FOREIGN KEY (`assigned_user_id`) REFERENCES `auth_user` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `shop_coupon`
--

LOCK TABLES `shop_coupon` WRITE;
/*!40000 ALTER TABLE `shop_coupon` DISABLE KEYS */;
INSERT INTO `shop_coupon` VALUES (1,'SALE90',9,1,1,1,NULL,'2026-05-01 03:49:41.636393',NULL),(2,'REWARD41628',50,1,0,1,NULL,'2026-05-01 06:13:32.822651',4),(3,'REWARD124631',50,1,0,1,NULL,'2026-05-04 01:05:24.458016',12);
/*!40000 ALTER TABLE `shop_coupon` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `shop_order`
--

DROP TABLE IF EXISTS `shop_order`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `shop_order` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `customer_name` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `email` varchar(254) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `address` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `total_price` decimal(10,2) NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `is_paid` tinyint(1) NOT NULL,
  `user_id` int DEFAULT NULL,
  `note` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `status` varchar(20) COLLATE utf8mb4_unicode_ci NOT NULL,
  PRIMARY KEY (`id`),
  KEY `shop_order_user_id_00aba627_fk_auth_user_id` (`user_id`),
  CONSTRAINT `shop_order_user_id_00aba627_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=31 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `shop_order`
--

LOCK TABLES `shop_order` WRITE;
/*!40000 ALTER TABLE `shop_order` DISABLE KEYS */;
INSERT INTO `shop_order` VALUES (1,'DORO10','DORO10@toolshop.com','',85000.00,'2026-04-06 18:51:32.143864',1,1,'','delivered'),(2,'DORO8','DORO8@toolshop.com','36, Hcm',270000.00,'2026-05-01 03:44:28.085018',1,4,'ok','delivered'),(3,'DORO8','DORO8@toolshop.com','36, Hcm',13650.00,'2026-05-01 04:02:13.556858',0,4,'1','delivered'),(4,'reii','reii@toolshop.com','bb, vvj',5000.00,'2026-05-01 04:25:11.160971',0,5,'1','delivered'),(5,'DORO8','DORO8@toolshop.com','36, Hcm',10500000.00,'2026-05-01 06:12:23.750596',1,4,'1','cancelled'),(6,'DORO9','DORO9@toolshop.com','46, hcm',150000.00,'2026-05-02 14:04:43.973538',1,8,'','delivered'),(7,'reii','rei@toolshop.com','bb, vvj',5000.00,'2026-05-02 14:25:13.774617',1,9,'','pending'),(8,'reii','rei@toolshop.com','bb, vvj',15133500.00,'2026-05-02 14:30:43.373001',1,9,'','pending'),(9,'rei','','',0.00,'2026-05-02 14:33:28.096144',1,9,'Trúng giải ĐẶC BIỆT: Giải Đặc Biệt (Xe Máy/iPhone)','cancelled'),(10,'DORO8','','',0.00,'2026-05-02 14:53:15.434749',1,4,'Trúng giải ĐẶC BIỆT: Giải Đặc Biệt (Xe Máy/iPhone)','pending'),(11,'DORO9','DORO8@toolshop.com','46, hcm',6160000.00,'2026-05-02 14:54:04.398534',1,4,'','pending'),(12,'DORO9','DORO8@toolshop.com','46, hcm',2400.00,'2026-05-02 15:10:39.547380',1,4,'KHÁCH YÊU CẦU TRẢ HÀNG','delivered'),(13,'DORO9','DORO8@toolshop.com','46, hcm',36000.00,'2026-05-03 15:57:57.706343',1,NULL,'KHÁCH YÊU CẦU TRẢ HÀNG','delivered'),(14,'DORO9','DORO8@toolshop.com','46, hcm',12000.00,'2026-05-03 16:35:49.241966',0,NULL,'','cancelled'),(15,'reycubu','','',0.00,'2026-05-04 00:31:22.481302',1,6,'Trúng giải ĐẶC BIỆT: Giải Đặc Biệt (Xe Máy/iPhone)','pending'),(16,'momo','momo@toolshop.com','56, hcm',15000.00,'2026-05-04 00:32:36.015820',0,10,'','pending'),(17,'momo','momo@toolshop.com','56, hcm',95000.00,'2026-05-04 00:45:01.981403',0,10,'','pending'),(18,'hau','hau@toolshop.com','36, TH',11123000.00,'2026-05-04 01:01:34.986350',1,12,'','confirmed'),(19,'hau','','',0.00,'2026-05-04 01:03:14.719406',1,12,'Trúng giải ĐẶC BIỆT: Giải Đặc Biệt (Xe Máy/iPhone)','pending'),(20,'momo','hau@toolshop.com','56, hcm',2400.00,'2026-05-04 01:27:54.008011',1,12,'','confirmed'),(21,'hau','ddnguyenhieuz9999@gmail.com','Nhận tại cửa hàng (Quà đặc biệt)',0.00,'2026-05-04 02:20:56.299404',1,12,'Trúng giải ĐẶC BIỆT: Giải Đặc Biệt (Xe Máy/iPhone)','pending'),(22,'hau','ddnguyenhieuz9999@gmail.com','Nhận tại cửa hàng (Quà đặc biệt)',0.00,'2026-05-04 02:21:14.327311',1,12,'Trúng giải ĐẶC BIỆT: Giải Đặc Biệt (Xe Máy/iPhone)','pending'),(23,'hau','ddnguyenhieuz9999@gmail.com','Nhận tại cửa hàng (Quà đặc biệt)',0.00,'2026-05-04 02:21:30.399738',1,12,'Trúng giải ĐẶC BIỆT: Giải Đặc Biệt (Xe Máy/iPhone)','pending'),(24,'hau','ddnguyenhieuz9999@gmail.com','Nhận tại cửa hàng (Quà đặc biệt)',0.00,'2026-05-04 02:21:44.408101',1,12,'Trúng giải ĐẶC BIỆT: Giải Đặc Biệt (Xe Máy/iPhone)','pending'),(25,'hau','ddnguyenhieuz9999@gmail.com','Nhận tại cửa hàng (Quà đặc biệt)',0.00,'2026-05-04 02:22:18.528163',1,12,'Trúng giải ĐẶC BIỆT: Giải Đặc Biệt (Xe Máy/iPhone)','pending'),(26,'hau','ddnguyenhieuz9999@gmail.com','Nhận tại cửa hàng (Quà đặc biệt)',0.00,'2026-05-04 02:22:27.415583',1,12,'Trúng giải ĐẶC BIỆT: Giải Đặc Biệt (Xe Máy/iPhone)','pending'),(27,'DORO8','ddminhnguoi8989@gmail.com','Nhận tại cửa hàng (Quà đặc biệt)',0.00,'2026-05-04 03:25:27.515533',1,4,'Trúng giải ĐẶC BIỆT: Giải Đặc Biệt (Xe Máy/iPhone)','cancelled'),(28,'DORO8','ddminhnguoi8989@gmail.com','36ggggg, ',26400.00,'2026-05-04 03:43:25.788561',0,NULL,'','cancelled'),(29,'DORO8','ddminhnguoi8989@gmail.com','36ggggg, ',126110.00,'2026-05-09 08:00:31.828215',1,13,'','shipping'),(30,'DORO8','ddminhnguoi8989@gmail.com','36ggggg, ',90000.00,'2026-05-11 12:08:46.208189',0,13,'','pending');
/*!40000 ALTER TABLE `shop_order` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `shop_orderitem`
--

DROP TABLE IF EXISTS `shop_orderitem`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `shop_orderitem` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `quantity` int unsigned NOT NULL,
  `price` decimal(10,0) NOT NULL,
  `order_id` bigint NOT NULL,
  `product_id` bigint NOT NULL,
  `seller_id` bigint DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `shop_orderitem_order_id_2f1b00cf_fk` (`order_id`),
  KEY `shop_orderitem_product_id_48153f22_fk` (`product_id`),
  KEY `shop_orderitem_seller_id_73042e68_fk_shop_sellerprofile_id` (`seller_id`),
  CONSTRAINT `shop_orderitem_order_id_2f1b00cf_fk` FOREIGN KEY (`order_id`) REFERENCES `shop_order` (`id`),
  CONSTRAINT `shop_orderitem_product_id_48153f22_fk` FOREIGN KEY (`product_id`) REFERENCES `shop_product` (`id`),
  CONSTRAINT `shop_orderitem_seller_id_73042e68_fk_shop_sellerprofile_id` FOREIGN KEY (`seller_id`) REFERENCES `shop_sellerprofile` (`id`),
  CONSTRAINT `shop_orderitem_chk_1` CHECK ((`quantity` >= 0))
) ENGINE=InnoDB AUTO_INCREMENT=27 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `shop_orderitem`
--

LOCK TABLES `shop_orderitem` WRITE;
/*!40000 ALTER TABLE `shop_orderitem` DISABLE KEYS */;
INSERT INTO `shop_orderitem` VALUES (1,1,85000,1,15,NULL),(2,6,45000,2,19,NULL),(3,1,15000,3,3,NULL),(4,1,5000,4,1,NULL),(5,30,350000,5,9,NULL),(6,10,15000,6,3,NULL),(7,1,5000,7,1,NULL),(8,1,5000,8,1,NULL),(9,35,45000,8,4,NULL),(10,41,350000,8,9,NULL),(11,22,350000,11,9,NULL),(12,1,3000,12,2,NULL),(13,3,15000,13,3,NULL),(14,1,15000,14,3,NULL),(15,1,15000,16,3,NULL),(16,19,5000,17,1,NULL),(17,31,350000,18,24,NULL),(18,91,3000,18,2,NULL),(19,1,3000,20,2,NULL),(20,1,3000,28,2,NULL),(21,2,15000,28,3,NULL),(22,1,15000,29,3,NULL),(23,2,55555,29,31,2),(24,2,25000,30,7,NULL),(25,3,15000,30,6,NULL),(26,1,5000,30,8,NULL);
/*!40000 ALTER TABLE `shop_orderitem` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `shop_product`
--

DROP TABLE IF EXISTS `shop_product`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `shop_product` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `name` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `price` int NOT NULL,
  `stock` int NOT NULL,
  `description` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `image` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `category` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `seller_id` bigint DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `shop_product_seller_id_8a4f1fdb_fk_shop_sellerprofile_id` (`seller_id`),
  CONSTRAINT `shop_product_seller_id_8a4f1fdb_fk_shop_sellerprofile_id` FOREIGN KEY (`seller_id`) REFERENCES `shop_sellerprofile` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=32 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `shop_product`
--

LOCK TABLES `shop_product` WRITE;
/*!40000 ALTER TABLE `shop_product` DISABLE KEYS */;
INSERT INTO `shop_product` VALUES (1,'Bút bi Thiên Long',5000,78,'Bút bi xanh chất lượng cao','products/but.jpg','',1,NULL),(2,'Bút chì 2B',3000,206,'Bút chì vẽ kỹ thuật','products/but.jpg','',1,NULL),(3,'Vở ô ly 200 trang',15000,181,'Vở học sinh chất lượng tốt','products/IMG_7691_80VNq8S.jpeg','viet',1,NULL),(4,'Sổ tay bìa cứng A5',45000,25,'Sổ tay 200 trang bìa cứng','products/IMG_7692_6jYA19s.jpeg','viet',1,NULL),(5,'Thước kẻ 30cm trong suốt',8000,150,'Thước nhựa trong suốt bền đẹp','products/thuoc.jpg','',1,NULL),(6,'Thước Ê ke nhôm',15000,47,'Thước Ê ke chất liệu nhôm bền bỉ','products/thuoc.jpg','',1,NULL),(7,'Compa học sinh',25000,78,'Compa vẽ đường tròn chính xác','products/IMG_7689_Fhk25j1.jpeg','viet',1,NULL),(8,'Gọt chì mini',5000,199,'Gọt chì nhỏ gọn tiện lợi','products/IMG_7688_2SDNtn3.jpeg','viet',1,NULL),(9,'Máy tính Casio fx-580',350000,28,'Máy tính khoa học đa năng','products/may_tinh_casino_fx.jpg','viet',1,NULL),(10,'Kéo văn phòng',12000,120,'Kéo cắt giấy sắc bén','products/keo.jpg','',1,NULL),(11,'Hộp bút nhựa',35000,70,'Hộp đựng bút nhiều ngăn','products/but.jpg','',1,NULL),(12,'Tẩy trắng',5000,250,'Tẩy học sinh không lem','products/IMG_7686_MY9SYix.jpeg','viet',1,NULL),(13,'Keo dán khô',12000,100,'Keo dán không bẩn tay','products/IMG_7685_pHcr6EB.jpeg','viet',1,NULL),(14,'Giấy Note 5 màu',18000,150,'Giấy ghi chú nhiều màu sắc','products/IMG_7684_xo2f7DT.jpeg','viet',1,NULL),(15,'Sổ tay bìa da cao cấp',85000,30,'Sổ tay cao cấp bìa da mềm','products/IMG_7692.jpeg','viet',1,NULL),(16,'Bút bi Thiên Long',5000,100,'Bút bi xanh chất lượng cao','products/but.jpg','',1,NULL),(17,'Bút chì 2B',3000,300,'Bút chì vẽ kỹ thuật','products/but.jpg','',1,NULL),(18,'Vở ô ly 200 trang',15000,200,'Vở học sinh chất lượng tốt','products/IMG_7691.jpeg','viet',1,NULL),(19,'Sổ tay bìa cứng A5',45000,54,'Sổ tay 200 trang bìa cứng','products/IMG_7690.jpeg','viet',1,NULL),(20,'Thước kẻ 30cm trong suốt',8000,150,'Thước nhựa trong suốt bền đẹp','products/thuoc.jpg','',1,NULL),(21,'Thước Ê ke nhôm',15000,50,'Thước Ê ke chất liệu nhôm bền bỉ','products/thuoc.jpg','',1,NULL),(22,'Compa học sinh',25000,80,'Compa vẽ đường tròn chính xác','products/IMG_7689.jpeg','viet',1,NULL),(23,'Gọt chì mini',5000,200,'Gọt chì nhỏ gọn tiện lợi','products/IMG_7688.jpeg','viet',1,NULL),(24,'Máy tính Casio fx-580',350000,50,'Máy tính khoa học đa năng','products/IMG_7687_1WLvZ2e.jpeg','viet',1,NULL),(25,'Kéo văn phòng',12000,120,'Kéo cắt giấy sắc bén','products/keo.jpg','',1,NULL),(26,'Hộp bút nhựa',35000,70,'Hộp đựng bút nhiều ngăn','products/but.jpg','',1,NULL),(27,'Tẩy trắng',5000,250,'Tẩy học sinh không lem','products/IMG_7686.jpeg','viet',1,NULL),(28,'Keo dán khô',12000,100,'Keo dán không bẩn tay','products/IMG_7685.jpeg','viet',1,NULL),(29,'Giấy Note 5 màu',18000,150,'Giấy ghi chú nhiều màu sắc','products/IMG_7684.jpeg','viet',1,NULL),(30,'Sổ tay bìa da cao cấp',85000,30,'Sổ tay cao cấp bìa da mềm','products/a9e3d424c275862fb31909446d8f1116.jpg','viet',1,NULL),(31,'ggg',55555,0,'v','','bút bb',1,2);
/*!40000 ALTER TABLE `shop_product` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `shop_promotion`
--

DROP TABLE IF EXISTS `shop_promotion`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `shop_promotion` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `title` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL,
  `content` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `start_date` datetime(6) DEFAULT NULL,
  `end_date` datetime(6) DEFAULT NULL,
  `promo_type` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  `created_at` datetime(6) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `shop_promotion`
--

LOCK TABLES `shop_promotion` WRITE;
/*!40000 ALTER TABLE `shop_promotion` DISABLE KEYS */;
/*!40000 ALTER TABLE `shop_promotion` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `shop_redeemitem`
--

DROP TABLE IF EXISTS `shop_redeemitem`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `shop_redeemitem` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `name` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL,
  `points_required` int NOT NULL,
  `item_type` varchar(20) COLLATE utf8mb4_unicode_ci NOT NULL,
  `coupon_discount` int DEFAULT NULL,
  `min_tier` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  `image` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `is_active` tinyint(1) NOT NULL,
  `product_id` bigint DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `shop_redeemitem_product_id_54c8e71b_fk_shop_product_id` (`product_id`),
  CONSTRAINT `shop_redeemitem_product_id_54c8e71b_fk_shop_product_id` FOREIGN KEY (`product_id`) REFERENCES `shop_product` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=8 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `shop_redeemitem`
--

LOCK TABLES `shop_redeemitem` WRITE;
/*!40000 ALTER TABLE `shop_redeemitem` DISABLE KEYS */;
INSERT INTO `shop_redeemitem` VALUES (1,'Mã Giảm 20%',1125,'coupon',20,'Bạc','',1,NULL),(2,'Mã Giảm 50%',4500,'coupon',50,'Vàng','',1,NULL),(3,'Combo 5 Vở kẻ ngang 200 trang',2500,'product',NULL,'Mới lập','',1,NULL),(4,'Bút bi nước mực xanh (Hộp 12 chiếc)',1500,'product',NULL,'Mới lập','',1,NULL),(5,'Sổ tay Planner 2026 cao cấp',3500,'product',NULL,'Mới lập','',1,NULL),(6,'Hộp bút đa năng',1800,'product',NULL,'Mới lập','',1,NULL),(7,'Voucher Giảm 50K',5000,'coupon',50,'Mới lập','',1,NULL);
/*!40000 ALTER TABLE `shop_redeemitem` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `shop_review`
--

DROP TABLE IF EXISTS `shop_review`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `shop_review` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `rating` int NOT NULL,
  `comment` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `is_hidden` tinyint(1) NOT NULL,
  `product_id` bigint NOT NULL,
  `user_id` int NOT NULL,
  `reply` longtext COLLATE utf8mb4_unicode_ci,
  PRIMARY KEY (`id`),
  KEY `shop_review_product_id_f74dddfd_fk_shop_product_id` (`product_id`),
  KEY `shop_review_user_id_02dce754_fk_auth_user_id` (`user_id`),
  CONSTRAINT `shop_review_product_id_f74dddfd_fk_shop_product_id` FOREIGN KEY (`product_id`) REFERENCES `shop_product` (`id`),
  CONSTRAINT `shop_review_user_id_02dce754_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `shop_review`
--

LOCK TABLES `shop_review` WRITE;
/*!40000 ALTER TABLE `shop_review` DISABLE KEYS */;
INSERT INTO `shop_review` VALUES (1,5,'sản phẩm ok','2026-05-04 00:33:14.201901',0,2,6,NULL),(2,5,'sp ferfect','2026-05-04 00:34:26.313626',0,3,10,NULL);
/*!40000 ALTER TABLE `shop_review` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `shop_sellercoupon`
--

DROP TABLE IF EXISTS `shop_sellercoupon`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `shop_sellercoupon` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `code` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  `discount_percent` int NOT NULL,
  `max_uses` int NOT NULL,
  `used_count` int NOT NULL,
  `min_order_value` int NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `expires_at` datetime(6) DEFAULT NULL,
  `seller_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `code` (`code`),
  KEY `shop_sellercoupon_seller_id_e4a9e99e_fk_shop_sellerprofile_id` (`seller_id`),
  CONSTRAINT `shop_sellercoupon_seller_id_e4a9e99e_fk_shop_sellerprofile_id` FOREIGN KEY (`seller_id`) REFERENCES `shop_sellerprofile` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `shop_sellercoupon`
--

LOCK TABLES `shop_sellercoupon` WRITE;
/*!40000 ALTER TABLE `shop_sellercoupon` DISABLE KEYS */;
INSERT INTO `shop_sellercoupon` VALUES (1,'SALE50',10,1,0,10000,1,'2026-07-06 00:00:00.000000',1);
/*!40000 ALTER TABLE `shop_sellercoupon` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `shop_sellerprofile`
--

DROP TABLE IF EXISTS `shop_sellerprofile`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `shop_sellerprofile` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `store_name` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL,
  `logo` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `description` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `phone` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  `address` varchar(500) COLLATE utf8mb4_unicode_ci NOT NULL,
  `policies` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `is_approved` tinyint(1) NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `user_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `user_id` (`user_id`),
  CONSTRAINT `shop_sellerprofile_user_id_98866f9b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `shop_sellerprofile`
--

LOCK TABLES `shop_sellerprofile` WRITE;
/*!40000 ALTER TABLE `shop_sellerprofile` DISABLE KEYS */;
INSERT INTO `shop_sellerprofile` VALUES (1,'reycubu','','ok con dê','00000000','trọ','',0,'2026-05-04 03:30:02.624474',4),(2,'reycubu7','','vv','00000000','','',1,'2026-05-09 07:08:19.648844',13);
/*!40000 ALTER TABLE `shop_sellerprofile` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `shop_shopconfig`
--

DROP TABLE IF EXISTS `shop_shopconfig`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `shop_shopconfig` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `shop_name` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL,
  `hotline` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  `email` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL,
  `address` varchar(500) COLLATE utf8mb4_unicode_ci NOT NULL,
  `slogan` varchar(300) COLLATE utf8mb4_unicode_ci NOT NULL,
  `website` varchar(300) COLLATE utf8mb4_unicode_ci NOT NULL,
  `facebook` varchar(300) COLLATE utf8mb4_unicode_ci NOT NULL,
  `zalo` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `email_from` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL,
  `email_display_name` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL,
  `email_subject` varchar(300) COLLATE utf8mb4_unicode_ci NOT NULL,
  `email_template` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `shop_shopconfig`
--

LOCK TABLES `shop_shopconfig` WRITE;
/*!40000 ALTER TABLE `shop_shopconfig` DISABLE KEYS */;
INSERT INTO `shop_shopconfig` VALUES (1,'ToolShop','','','','','','','','ddnguyenhieuz9999@gmail.com','ToolShop','Xác nhận đơn hàng','');
/*!40000 ALTER TABLE `shop_shopconfig` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `shop_spinhistory`
--

DROP TABLE IF EXISTS `shop_spinhistory`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `shop_spinhistory` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `prize_name` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `user_id` int NOT NULL,
  PRIMARY KEY (`id`),
  KEY `shop_spinhistory_user_id_85d59978_fk_auth_user_id` (`user_id`),
  CONSTRAINT `shop_spinhistory_user_id_85d59978_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=32 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `shop_spinhistory`
--

LOCK TABLES `shop_spinhistory` WRITE;
/*!40000 ALTER TABLE `shop_spinhistory` DISABLE KEYS */;
INSERT INTO `shop_spinhistory` VALUES (1,'May Mắn','2026-05-01 06:50:18.061336',4),(2,'Cộng 10 Điểm','2026-05-01 06:50:24.222794',4),(3,'Cộng 10 Điểm','2026-05-01 06:50:33.942714',4),(4,'Thêm Lượt','2026-05-01 06:50:42.586618',4),(5,'May Mắn','2026-05-01 07:01:09.144367',4),(6,'May Mắn','2026-05-01 07:01:17.918039',4),(7,'May Mắn','2026-05-02 12:53:04.235005',4),(8,'Cộng 10 Điểm','2026-05-02 13:27:42.036328',4),(9,'Thêm 2 Lượt Quay','2026-05-02 14:33:20.256011',9),(10,'Giải Đặc Biệt (Xe Máy/iPhone)','2026-05-02 14:33:28.101681',9),(11,'Cộng 100 Điểm','2026-05-02 14:33:37.658910',9),(12,'Cộng 10 Điểm','2026-05-02 14:33:44.698883',9),(13,'Giải Đặc Biệt (Xe Máy/iPhone)','2026-05-02 14:53:15.441802',4),(14,'Cộng 100 Điểm','2026-05-03 16:34:15.726514',4),(15,'Giải Đặc Biệt (Xe Máy/iPhone)','2026-05-04 00:31:22.491672',6),(16,'Gần Trúng Rồi','2026-05-04 01:02:47.798962',12),(17,'Thêm 1 Lượt Quay','2026-05-04 01:02:56.707726',12),(18,'Thêm 1 Lượt Quay','2026-05-04 01:03:03.857720',12),(19,'Giải Đặc Biệt (Xe Máy/iPhone)','2026-05-04 01:03:14.736363',12),(20,'Cộng 10 Điểm','2026-05-04 01:04:11.265225',12),(21,'Chúc May Mắn Lần Sau','2026-05-04 02:20:48.015925',12),(22,'Giải Đặc Biệt (Xe Máy/iPhone)','2026-05-04 02:20:56.314119',12),(23,'Giải Đặc Biệt (Xe Máy/iPhone)','2026-05-04 02:21:14.342978',12),(24,'Cộng 50 Điểm','2026-05-04 02:21:23.349181',12),(25,'Giải Đặc Biệt (Xe Máy/iPhone)','2026-05-04 02:21:30.414185',12),(26,'Chúc May Mắn Lần Sau','2026-05-04 02:21:37.264338',12),(27,'Giải Đặc Biệt (Xe Máy/iPhone)','2026-05-04 02:21:44.423565',12),(28,'Cộng 10 Điểm','2026-05-04 02:22:07.151984',12),(29,'Giải Đặc Biệt (Xe Máy/iPhone)','2026-05-04 02:22:18.539350',12),(30,'Giải Đặc Biệt (Xe Máy/iPhone)','2026-05-04 02:22:27.429149',12),(31,'Giải Đặc Biệt (Xe Máy/iPhone)','2026-05-04 03:25:27.522279',4);
/*!40000 ALTER TABLE `shop_spinhistory` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `shop_spinprize`
--

DROP TABLE IF EXISTS `shop_spinprize`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `shop_spinprize` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `name` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `probability` double NOT NULL,
  `prize_type` varchar(20) COLLATE utf8mb4_unicode_ci NOT NULL,
  `points_reward` int NOT NULL,
  `image` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `product_id` bigint DEFAULT NULL,
  `target_tier` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  PRIMARY KEY (`id`),
  KEY `shop_spinprize_product_id_cac5b6dd_fk_shop_product_id` (`product_id`),
  CONSTRAINT `shop_spinprize_product_id_cac5b6dd_fk_shop_product_id` FOREIGN KEY (`product_id`) REFERENCES `shop_product` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=13 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `shop_spinprize`
--

LOCK TABLES `shop_spinprize` WRITE;
/*!40000 ALTER TABLE `shop_spinprize` DISABLE KEYS */;
INSERT INTO `shop_spinprize` VALUES (5,'Giải Đặc Biệt (Xe Máy/iPhone)',90,'grand',0,'',NULL,'all'),(6,'Cộng 10 Điểm',20,'points',10,'',NULL,'all'),(7,'Thêm 1 Lượt Quay',15,'ticket',0,'',NULL,'all'),(8,'Chúc May Mắn Lần Sau',30,'none',0,'',NULL,'all'),(9,'Cộng 50 Điểm',5,'points',50,'',NULL,'all'),(10,'Thêm 2 Lượt Quay',5,'ticket',0,'',NULL,'all'),(11,'Gần Trúng Rồi',20,'none',0,'',NULL,'all'),(12,'Cộng 100 Điểm',4.9999,'points',100,'',NULL,'all');
/*!40000 ALTER TABLE `shop_spinprize` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `shop_userprofile`
--

DROP TABLE IF EXISTS `shop_userprofile`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `shop_userprofile` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `total_spent` decimal(12,0) NOT NULL,
  `points` int NOT NULL,
  `spin_tickets` int NOT NULL,
  `user_id` int NOT NULL,
  `avatar` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `default_address` varchar(500) COLLATE utf8mb4_unicode_ci NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `user_id` (`user_id`),
  CONSTRAINT `shop_userprofile_user_id_f68b553c_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=11 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `shop_userprofile`
--

LOCK TABLES `shop_userprofile` WRITE;
/*!40000 ALTER TABLE `shop_userprofile` DISABLE KEYS */;
INSERT INTO `shop_userprofile` VALUES (1,16698400,165114,61,4,'avatars/Screenshot_2026-05-03_222819.png','36ggggg'),(2,150000,1500,0,8,NULL,''),(4,15138500,151495,148,9,NULL,''),(5,0,0,10,5,NULL,''),(6,0,0,0,10,NULL,''),(7,0,0,99,6,NULL,''),(9,11125400,106824,198,12,NULL,''),(10,126110,1261,1,13,'','');
/*!40000 ALTER TABLE `shop_userprofile` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Dumping routines for database 'toolshop_db'
--
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-05-14  9:23:15
