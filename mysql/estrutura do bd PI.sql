
create table usuarios (
id_usuario int primary key auto_increment,
nome varchar(50) not null,
email varchar(50) not null unique,
senha varchar(12) not null
);

CREATE TABLE solicitacoes (
  id_solicitacoes INT PRIMARY KEY AUTO_INCREMENT,
  id_usuario INT,
  assunto ENUM(
    'Veiculo','Reserva','Contrato','Pagamento','Cliente',
    'Manutencao','Documentacao','Multa','Devolucao','Retirada'
  ) NOT NULL,
  tipo_solicitacao ENUM(
    'Problema','Solicitacao','Cancelamento','Alteracao','Consulta','Reclamacao'
  ) NOT NULL,
  descricao VARCHAR(100),
  prioridade ENUM('Baixa','Media','Alta') NOT NULL,
  `status` ENUM('Aberta','Em andamento','Fechado') NOT NULL,
  data_abertura DATE NOT NULL,
  data_fechamento DATE,
  FOREIGN KEY (id_usuario) REFERENCES usuarios(id_usuario)
);


