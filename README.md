# PI1-SI-2026 - Time 3
## Sistema de Gerenciamento de Solicitacoes Corporativas

---

## Equipe

Time 3

- Vicente Dei Santi Montanheiro
- Lucas Ribeiro Cavalcante Lima
- Bruno Cunha Beltramini
- Caio Marion Penteado Bueno
- Guilherme Akira Odo Lopes

---

## Descricao do Projeto

Sistema desenvolvido para gerenciar solicitacoes internas de uma locadora de veiculos. A aplicacao permite autenticar usuarios, cadastrar novos usuarios, abrir solicitacoes, acompanhar registros, consultar informacoes, atualizar status e excluir dados cadastrados.

O sistema possui interface grafica desenvolvida em Tkinter e integracao com banco de dados MySQL para persistencia das informacoes.

---

## Tecnologias Utilizadas

- Python
- Tkinter
- ttk
- MySQL
- mysql-connector-python
- GitHub

---

## Como Executar

1. Criar a estrutura do banco de dados usando o arquivo:

```text
mysql/estrutura do bd PI.sql
```

2. Conferir os dados de conexao em:

```text
python/conexao.py
```

3. Executar o sistema pelo arquivo principal:

```bash
python python/main.py
```

---

## Arquivos Principais

| Arquivo | Responsabilidade |
|----------|------------------|
| `python/main.py` | Inicializa a aplicacao, configura estilos, abre o login e exibe a selecao de modulo |
| `python/auth.py` | Controla login e cadastro inicial de usuarios |
| `python/crud_usuarios.py` | CRUD de usuarios |
| `python/crud_solicitacoes.py` | CRUD de solicitacoes, abertura, exclusao e atualizacao de status |
| `python/consultas.py` | Tela de consultas com filtros e listagens |
| `python/conexao.py` | Conexao com o banco MySQL |
| `python/utils.py` | Funcoes auxiliares de tela |
| `mysql/estrutura do bd PI.sql` | Script de criacao das tabelas |

---

## Funcionalidades Implementadas

- Login com email e senha
- Cadastro inicial de usuario pela tela de autenticacao
- Selecao de modulo apos login
- CRUD de usuarios
- Abertura de solicitacoes vinculadas ao usuario logado
- Calculo automatico de prioridade
- Listagem de solicitacoes
- Visualizacao da descricao da solicitacao selecionada
- Atualizacao de status da solicitacao em janela especifica
- Registro automatico da data de fechamento quando o status comeca com "Fech"
- Exclusao de solicitacoes
- Tela de consultas com abas para solicitacoes e solicitantes
- Filtros de solicitacoes por status, prioridade e solicitante
- Busca de solicitantes por nome
- Contagem de solicitacoes por solicitante
- Botao para trocar de conta

---

## Requisitos Funcionais

- RF00 - Autenticacao de Usuario (Login)
- RF01 - Cadastro de Solicitante
- RF02 - Abertura de Solicitacao
- RF03 - Prioridade Automatica
- RF04 - Acompanhamento e Consultas
- RF05 - Gerenciamento de Usuarios
- RF06 - Selecao de Modulo do Sistema
- RF07 - Atualizacao de Status da Solicitacao
- RF08 - Exclusao de Solicitacoes
- RF09 - Consultas com Filtros
- RF10 - Troca de Conta

---

## Mapeamento do Sistema

| Requisito | Funcionalidade | Tela/Modulo |
|----------|----------------|-------------|
| RF00 | Autenticacao de usuario | Tela de Login |
| RF01 | Cadastro de usuario | Tela de Cadastro |
| RF02 | Abertura de solicitacao | Janela Nova Solicitacao |
| RF03 | Calculo de prioridade | Processamento interno em Python |
| RF04 | Acompanhamento e listagem | CRUD de Solicitacoes |
| RF05 | Gerenciamento de usuarios | CRUD de Usuarios |
| RF06 | Escolha de modulo | Tela de Selecao de Modulo |
| RF07 | Atualizacao de status | Janela Atualizar Status |
| RF08 | Exclusao de solicitacoes | CRUD de Solicitacoes |
| RF09 | Consultas com filtros | Tela Consultas |
| RF10 | Troca de conta | Tela de Selecao de Modulo |

---

## Fluxo do Sistema

1. O usuario acessa a tela de login.
2. Caso nao possua cadastro, pode acessar a tela de cadastro.
3. Apos login valido, o sistema fecha a janela de autenticacao.
4. A tela principal exibe a selecao de modulo.
5. O usuario pode acessar:
   - Modulo de Usuarios
   - Modulo de Solicitacoes
   - Modulo de Consultas/Estatisticas
6. No modulo de usuarios, e possivel inserir, listar, atualizar, excluir, limpar e recarregar usuarios.
7. No modulo de solicitacoes, e possivel abrir nova solicitacao, listar registros, atualizar status, excluir, limpar selecao e recarregar a tabela.
8. Na tela de consultas, e possivel filtrar solicitacoes e consultar solicitantes.
9. O usuario pode trocar de conta pela tela de selecao de modulo.

---

## Estrutura do Banco de Dados

### Tabela: `usuarios`

| Campo | Tipo SQL | Restricoes | Descricao |
|-------|----------|------------|-----------|
| id_usuario | INT | PK, AUTO_INCREMENT | Identificador do usuario |
| nome | VARCHAR(50) | NOT NULL | Nome do usuario |
| email | VARCHAR(50) | NOT NULL, UNIQUE | Email usado no login |
| senha | VARCHAR(12) | NOT NULL | Senha do usuario |

Observacao: o codigo atual nao utiliza campo de data de nascimento.

---

### Tabela: `solicitacoes`

| Campo | Tipo SQL | Restricoes | Descricao |
|-------|----------|------------|-----------|
| id_solicitacoes | INT | PK, AUTO_INCREMENT | Identificador da solicitacao |
| id_usuario | INT | FK | Usuario responsavel pela solicitacao |
| tipo_problema | ENUM | NOT NULL | Assunto ou tipo do problema |
| tipo_solicitacao | ENUM | NOT NULL | Tipo da solicitacao |
| descricao | VARCHAR(100) | Opcional | Descricao da solicitacao |
| prioridade | ENUM | NOT NULL | Prioridade calculada pelo sistema |
| status | ENUM | NOT NULL | Status da solicitacao |
| data_abertura | DATE | NOT NULL | Data de abertura |
| data_fechamento | DATE | Opcional | Data de encerramento |

Observacao: o codigo possui compatibilidade para `id_solicitacao` e `id_solicitacoes`, mas o script SQL do projeto usa `id_solicitacoes`.

---

## Valores ENUM no SQL

### `tipo_problema`

- Manutencao de veiculo
- Devolucao e atraso
- Reclamacao de cliente
- Solicitacao de locacao

### `tipo_solicitacao`

- Problema
- Reserva
- manutencao

### `status`

- Aberta
- Em andamento
- Fechado

### `prioridade`

- Baixa
- Media
- Alta

---

## Regras de Prioridade

A prioridade nao e informada manualmente pelo usuario. Ela e calculada no backend em Python durante a abertura da solicitacao.

Regras implementadas em `python/crud_solicitacoes.py`:

```python
if "manutencao" in problema and "manutencao" in solicitacao:
    base = "Alta"
elif "devolucao" in problema:
    base = "Alta"
elif "reclamacao" in problema or "reserva" in solicitacao:
    base = "Media"
else:
    base = "Baixa"
```

O sistema normaliza os textos para comparar valores com ou sem acentos e retorna uma prioridade compativel com os valores existentes no banco.

---

## Detalhamento dos Requisitos

### RF00 - Autenticacao de Usuario

Permite que o usuario acesse o sistema usando email e senha previamente cadastrados.

Regras:

- Email e senha sao obrigatorios.
- O email deve existir no banco.
- A senha deve corresponder ao email informado.
- Em caso de erro, o sistema exibe mensagem de falha.

---

### RF01 - Cadastro de Solicitante

Permite cadastrar usuarios pela tela de cadastro.

Regras:

- Nome, email e senha sao obrigatorios.
- O email deve ser unico.
- A senha deve ter no maximo 12 caracteres.
- Apos cadastro bem-sucedido, o sistema retorna para a tela de login.

---

### RF02 - Abertura de Solicitacao

Permite registrar solicitacoes vinculadas ao usuario logado.

Campos usados:

- Tipo da solicitacao
- Assunto
- Descricao
- Usuario logado
- Data atual
- Status inicial
- Prioridade calculada

---

### RF03 - Prioridade Automatica

Calcula automaticamente a prioridade com base no assunto e no tipo da solicitacao.

Niveis:

- Baixa
- Media
- Alta

---

### RF04 - Acompanhamento e Consultas

Permite listar solicitacoes cadastradas em tabela, visualizar o solicitante, status, prioridade, datas e descricao.

No CRUD de solicitacoes, ao selecionar uma linha, a descricao aparece em destaque acima da tabela.

---

### RF05 - Gerenciamento de Usuarios

Permite:

- Inserir usuario
- Listar usuarios
- Selecionar usuario na tabela
- Atualizar nome, email e senha
- Excluir usuario
- Limpar campos
- Recarregar tabela

---

### RF06 - Selecao de Modulo do Sistema

Apos o login, o usuario escolhe o modulo que deseja acessar.

Modulos disponiveis:

- Modulo de Usuarios
- Modulo de Solicitacoes
- Modulo de Estatisticas/Consultas

---

### RF07 - Atualizacao de Status da Solicitacao

Permite alterar o status de uma solicitacao selecionada.

Regras:

- O usuario deve selecionar uma solicitacao na tabela.
- O sistema abre uma janela de atualizacao.
- O usuario escolhe o novo status.
- O sistema salva a alteracao no banco.
- Quando o novo status comeca com "Fech", o sistema registra a data atual em `data_fechamento`.
- Quando o status nao e de fechamento, `data_fechamento` fica como `NULL`.

---

### RF08 - Exclusao de Solicitacoes

Permite excluir uma solicitacao selecionada no CRUD de solicitacoes.

Regras:

- O usuario deve selecionar uma solicitacao.
- O sistema pede confirmacao antes de excluir.
- Apos a exclusao, a tabela e recarregada.

---

### RF09 - Consultas com Filtros

Permite consultar dados em uma janela separada com abas.

Aba de solicitacoes:

- Filtro por status
- Filtro por prioridade
- Filtro por nome do solicitante
- Total de registros encontrados

Aba de solicitantes:

- Busca por nome
- Listagem de usuarios
- Total de solicitacoes por usuario

---

### RF10 - Troca de Conta

Permite retornar para a tela de login sem encerrar completamente a aplicacao.

---

## Requisitos Nao Funcionais

- Interface grafica desktop em Tkinter
- Uso de componentes `ttk`
- Banco de dados MySQL
- Persistencia de dados
- Validacao de campos obrigatorios
- Mensagens de erro e sucesso com `messagebox`
- Navegacao simples entre telas
- Janela principal centralizada
- Layout com tamanho fixo

---

## Telas do Sistema

### Tela de Login

![Tela Login](docs/Tela_Login.png)

---

### Tela de Cadastro

![Tela Cadastro](docs/Tela_Cadastro.png)

---

### Tela de Selecao de Modulo

![Tela Selecao](docs/Tela_Selecao_Modulo.png)

---

### Tela de CRUD de Usuarios

![Tela CRUD Usuarios](docs/Tela_CRUD_Usuarios.png)

---

### Tela de CRUD de Solicitacoes

![Tela CRUD Solicitacoes](docs/Tela_Principal.png)

Observacao: no codigo atual, a tela de atualizacao de status e aberta pelo botao "Atualizar Status" apos selecionar uma solicitacao.

---

### Tela de Atualizacao de Status

![Tela Atualizar Status](docs/Tela_Atualizar_Status.png)

---

### Tela de Abertura de Solicitacao

![Tela Solicitacao](docs/Tela_Adicionar_Solicitação.png)

---

### Fluxo de Navegacao do Sistema

![Fluxo](docs/Fluxo_de_Navegação.png)

---

## Pendencias e Pontos Nao Implementados

- A tela chamada no menu como "Modulo de Estatisticas" abre a tela de consultas, mas nao exibe graficos ou indicadores estatisticos.
- Existe uma funcao `pagina_estatisticas` em `python/main.py` com mensagem de manutencao, porem ela nao esta sendo chamada pelo botao principal.
- O script SQL usa ENUMs especificos para `tipo_problema` e `tipo_solicitacao`, enquanto o codigo usa listas padrao mais amplas para preencher os comboboxes. Esses valores precisam ser alinhados para evitar erro ao inserir solicitacoes no MySQL.
- O banco nao possui campo `data_nascimento`, apesar de esse campo aparecer em versoes anteriores da documentacao.
- As senhas sao armazenadas em texto puro. Nao ha criptografia ou hash de senha implementado.
- Nao ha controle de perfil/permissao. Qualquer usuario logado pode acessar o CRUD de usuarios.
- Nao ha validacao de formato de email.
- Nao ha tela de edicao completa de solicitacao; o sistema permite atualizar apenas o status e excluir a solicitacao.
- Nao ha relatorios exportaveis.
- Nao ha testes automatizados no projeto.

---

## Observacoes Tecnicas

- A conexao com o banco esta configurada diretamente em `python/conexao.py`.
- A tela de consultas (`python/consultas.py`) cria uma conexao propria ao importar o modulo.
- O projeto usa textos sem acentos em boa parte do codigo e do SQL, por isso este README tambem prioriza nomes sem acentos para manter consistencia tecnica com os arquivos atuais.
