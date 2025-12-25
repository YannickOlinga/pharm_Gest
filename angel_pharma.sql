-- phpMyAdmin SQL Dump
-- version 5.2.0
-- https://www.phpmyadmin.net/
--
-- Hôte : 127.0.0.1:3306
-- Généré le : ven. 28 fév. 2025 à 04:46
-- Version du serveur : 8.0.31
-- Version de PHP : 8.0.26

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Base de données : `angel_pharma`
--

-- --------------------------------------------------------

--
-- Structure de la table `medicament`
--

DROP TABLE IF EXISTS `medicament`;
CREATE TABLE IF NOT EXISTS `medicament` (
  `id` int NOT NULL AUTO_INCREMENT,
  `nom` varchar(255) NOT NULL,
  `description` text,
  `quantite` int NOT NULL,
  `prix` double NOT NULL,
  `date_expiration` date NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=MyISAM AUTO_INCREMENT=30 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Déchargement des données de la table `medicament`
--

INSERT INTO `medicament` (`id`, `nom`, `description`, `quantite`, `prix`, `date_expiration`) VALUES
(10, 'Paracétamol', 'Antidouleur et antipyrétique', 100, 500, '2025-12-31'),
(8, 'Paracetamole', NULL, 40, 20000, '0000-00-00'),
(9, 'ciclophenac', NULL, 13, 120000, '0000-00-00'),
(11, 'Ibuprofène', 'Anti-inflammatoire non stéroïdien', 150, 800, '2024-11-30'),
(12, 'Amoxicilline', 'Antibiotique à large spectre', 200, 1200, '2025-10-15'),
(13, 'Doliprane', 'Antidouleur et antipyrétique', 300, 600, '2026-01-20'),
(14, 'Voltarène', 'Anti-inflammatoire et antalgique', 50, 1500, '2024-09-25'),
(15, 'Smecta', 'Traitement des diarrhées', 500, 300, '2025-08-10'),
(16, 'Efferalgan', 'Antidouleur et antipyrétique', 250, 700, '2025-07-05'),
(17, 'Augmentin', 'Antibiotique combiné', 100, 2000, '2024-12-15'),
(18, 'Spasfon', 'Antispasmodique', 400, 900, '2025-06-30'),
(19, 'Nifluril', 'Anti-inflammatoire et antalgique', 75, 1000, '2024-10-20'),
(20, 'Dafalgan', 'Antidouleur et antipyrétique', 200, 500, '2025-05-15'),
(21, 'Zyrtec', 'Antihistaminique', 300, 1200, '2026-02-28'),
(22, 'Levothyrox', 'Traitement de l’hypothyroïdie', 150, 1500, '2025-11-10'),
(23, 'Kardégic', 'Anticoagulant', 100, 800, '2024-08-25'),
(24, 'Lévothyroxine', 'Traitement de l’hypothyroïdie', 200, 1500, '2025-09-30'),
(25, 'Dexeryl', 'Crème hydratante', 500, 400, '2026-03-15'),
(26, 'Biafine', 'Crème pour brûlures', 300, 600, '2025-04-20'),
(27, 'Gaviscon', 'Traitement des brûlures d’estomac', 400, 700, '2024-07-10'),
(28, 'Mopral', 'Traitement des ulcères gastriques', 100, 1000, '2025-03-25'),
(29, 'Imodium', 'Traitement des diarrhées aiguës', 200, 500, '2024-06-30');

-- --------------------------------------------------------

--
-- Structure de la table `pharmacien`
--

DROP TABLE IF EXISTS `pharmacien`;
CREATE TABLE IF NOT EXISTS `pharmacien` (
  `id` int NOT NULL AUTO_INCREMENT,
  `nom` varchar(100) NOT NULL,
  `prenom` varchar(100) NOT NULL,
  `email` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `telephone` varchar(100) NOT NULL,
  `password` varchar(255) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Déchargement des données de la table `pharmacien`
--

INSERT INTO `pharmacien` (`id`, `nom`, `prenom`, `email`, `telephone`, `password`) VALUES
(1, 'TCHANTEO', 'magloire', 'magloire.tchanteo@gmail.com', '693248671', 'Magloire@237'),
(2, 'ANGEL', 'BAFANG', 'angel@gmail.com', '698214310', 'angel@237'),
(3, 'pharma', 'phama', 'pharma@gmail.com', '', 'pharma@237');

-- --------------------------------------------------------

--
-- Structure de la table `prescription`
--

DROP TABLE IF EXISTS `prescription`;
CREATE TABLE IF NOT EXISTS `prescription` (
  `id` int NOT NULL AUTO_INCREMENT,
  `nomClient` varchar(100) NOT NULL,
  `medicament` varchar(100) NOT NULL,
  `quantite` int NOT NULL,
  `datePrescription` date NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=MyISAM AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Déchargement des données de la table `prescription`
--

INSERT INTO `prescription` (`id`, `nomClient`, `medicament`, `quantite`, `datePrescription`) VALUES
(1, 'Angel', 'Paracetamole', 5, '2024-12-14'),
(2, 'Magloire', 'Paracetamole', 2, '2024-12-14'),
(3, 'Maele', 'Metro', 2, '2025-02-09'),
(4, 'igu7yt', 'jjoo', 1, '2025-02-28');

-- --------------------------------------------------------

--
-- Structure de la table `vente`
--

DROP TABLE IF EXISTS `vente`;
CREATE TABLE IF NOT EXISTS `vente` (
  `id` int NOT NULL AUTO_INCREMENT,
  `medicament_id` int NOT NULL,
  `quantite_vendue` int NOT NULL,
  `prix_total` decimal(10,2) NOT NULL,
  `date_vente` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `medicament_id` (`medicament_id`)
) ENGINE=MyISAM AUTO_INCREMENT=30 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Déchargement des données de la table `vente`
--

INSERT INTO `vente` (`id`, `medicament_id`, `quantite_vendue`, `prix_total`, `date_vente`) VALUES
(22, 6, -10, '-120.00', '2025-02-10 08:41:08'),
(21, 5, 1, '15000.00', '2025-02-10 08:40:47'),
(20, 5, 1, '15000.00', '2025-02-10 08:40:29'),
(19, 5, 1, '15000.00', '2025-02-10 08:40:27'),
(18, 5, 1, '15000.00', '2025-02-10 08:40:21'),
(17, 4, 1, '10.00', '2025-02-10 08:40:15'),
(16, 6, 11, '132.00', '2025-02-10 08:39:46'),
(15, 6, 11, '132.00', '2025-02-10 08:39:39'),
(14, 5, 2, '30000.00', '2025-02-10 08:37:55'),
(13, 5, 2, '30000.00', '2025-02-10 08:37:46'),
(12, 4, 2, '20.00', '2025-02-10 08:33:55'),
(23, 6, 20, '240.00', '2025-02-10 08:41:32'),
(24, 7, 2, '2000.00', '2025-02-10 10:03:34'),
(25, 7, 4, '4000.00', '2025-02-10 13:32:43'),
(26, 7, 4, '4000.00', '2025-02-10 13:33:24'),
(27, 7, 5, '5000.00', '2025-02-10 13:39:56'),
(28, 8, 2, '40000.00', '2025-02-28 04:09:34'),
(29, 8, 10, '200000.00', '2025-02-28 04:09:56');
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
