CREATE TABLE IF NOT EXISTS contatos (

    telefone VARCHAR(30) PRIMARY KEY,

    nome VARCHAR(50),

    etapa VARCHAR(50) DEFAULT 'MENU',

    atendimento_humano BOOLEAN DEFAULT FALSE,

    conversa_ativa BOOLEAN DEFAULT FALSE,

    saudacao_enviada BOOLEAN DEFAULT FALSE,

    ultima_interacao TIMESTAMP,

    criado_em TIMESTAMP DEFAULT NOW(),

    atualizado_em TIMESTAMP DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS mensagens (

    id SERIAL PRIMARY KEY,

    telefone VARCHAR(30),

    mensagem TEXT,

    direcao VARCHAR(20),

    atendente VARCHAR(255),

    criado_em TIMESTAMP DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS pix_validacoes (

    id SERIAL PRIMARY KEY,

    telefone VARCHAR(30),

    valor_esperado NUMERIC(10,2),

    valor_detectado NUMERIC(10,2),

    recebedor VARCHAR(255),

    validado BOOLEAN DEFAULT FALSE,

    comprovante TEXT,

    texto_extraido TEXT,

    criado_em TIMESTAMP DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS atendimentos (

    id SERIAL PRIMARY KEY,

    telefone VARCHAR(30),

    atendente VARCHAR(255),

    status VARCHAR(50) DEFAULT 'ABERTO',

    iniciado_em TIMESTAMP DEFAULT NOW(),

    finalizado_em TIMESTAMP
);

CREATE INDEX idx_contatos_telefone
ON contatos(telefone);

CREATE INDEX idx_mensagens_telefone
ON mensagens(telefone);

CREATE INDEX idx_pix_telefone
ON pix_validacoes(telefone);