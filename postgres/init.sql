CREATE TABLE IF NOT EXISTS contatos (
);


CREATE TABLE IF NOT EXISTS mensagens (

    id SERIAL PRIMARY KEY,

    telefone VARCHAR(30),

    mensagem TEXT,

    tipo VARCHAR(30),

    direcao VARCHAR(20),

    media_url TEXT,

    atendente VARCHAR(255),

    criado_em TIMESTAMP DEFAULT NOW()
);


CREATE TABLE IF NOT EXISTS mensagens_template (

    id SERIAL PRIMARY KEY,

    codigo VARCHAR(100) UNIQUE,

    titulo VARCHAR(255),

    mensagem TEXT,

    ativo BOOLEAN DEFAULT true,

    criado_em TIMESTAMP DEFAULT NOW()
);


CREATE TABLE IF NOT EXISTS batizado_fogueira (

    id SERIAL PRIMARY KEY,

    telefone VARCHAR(30),

    nome_participante VARCHAR(255),

    idade_participante INTEGER,

    responsavel VARCHAR(255),

    criado_em TIMESTAMP DEFAULT NOW()
);


CREATE TABLE IF NOT EXISTS doacoes (

    id SERIAL PRIMARY KEY,

    telefone VARCHAR(30),

    valor NUMERIC(10,2),

    comprovante TEXT,

    validado BOOLEAN DEFAULT false,

    criado_em TIMESTAMP DEFAULT NOW()
);