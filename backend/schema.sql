-- Script SQL para criar o banco de dados e tabelas
-- BarbearIA - Sistema de Gerenciamento de Barbearia

-- Criar banco de dados
CREATE DATABASE IF NOT EXISTS barbearia_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE barbearia_db;

-- Tabela de Clientes
CREATE TABLE IF NOT EXISTS clientes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    email VARCHAR(255) NOT NULL,
    senha_hash VARCHAR(255) NOT NULL,
    telefone VARCHAR(20) NOT NULL,
    foto_url VARCHAR(500),
    ativo BOOLEAN DEFAULT TRUE,
    INDEX idx_email_ativo (email, ativo),
    INDEX idx_ativo (ativo),
    UNIQUE KEY unique_email_ativo (email, ativo)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Tabela de Funcionários
CREATE TABLE IF NOT EXISTS funcionarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    email VARCHAR(255) NOT NULL,
    senha_hash VARCHAR(255) NOT NULL,
    barbeiro BOOLEAN DEFAULT FALSE,
    admin BOOLEAN DEFAULT FALSE,
    foto_url VARCHAR(500),
    ativo BOOLEAN DEFAULT TRUE,
    INDEX idx_email_ativo (email, ativo),
    INDEX idx_barbeiro (barbeiro),
    INDEX idx_ativo (ativo),
    UNIQUE KEY unique_email_ativo (email, ativo)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;