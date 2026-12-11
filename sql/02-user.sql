CREATE USER IF NOT EXISTS 'app_biblioteca'@'%' IDENTIFIED BY 'SenhaForte123!';
GRANT SELECT, INSERT, UPDATE, DELETE ON biblioteca.* TO 'app_biblioteca'@'%';
FLUSH PRIVILEGES;
