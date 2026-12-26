CREATE TABLE pessoas(id INTEGER PRIMARY KEY,nome TEXT,funcao TEXT);
CREATE TABLE eventos(id INTEGER PRIMARY KEY,pessoa_id INTEGER,local TEXT,horario TEXT,tipo TEXT);
CREATE TABLE mensagens(id INTEGER PRIMARY KEY,remetente_id INTEGER,texto TEXT,horario TEXT);
INSERT INTO pessoas VALUES(1,'Professor fictício A','vítima'),(2,'Pessoa B','suspeita'),(3,'Pessoa C','suspeita'),(4,'Pessoa D','testemunha');
INSERT INTO eventos VALUES(1,1,'sala professores','17:50','entrada'),(2,2,'sala professores','18:10','entrada'),(3,3,'biblioteca','18:10','câmera'),(4,4,'corredor','18:15','testemunha');
INSERT INTO mensagens VALUES(1,2,'Precisamos conversar sobre prova vazada','17:55');
