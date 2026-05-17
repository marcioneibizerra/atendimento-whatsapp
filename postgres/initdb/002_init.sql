CREATE TABLE IF NOT EXISTS batizado_fogueira ( 
    id SERIAL PRIMARY KEY, 
    telefone VARCHAR(30), 
    nome VARCHAR(255), 
    padrinhos TEXT, 
    observacoes TEXT,
    pagamento BOOLEAN DEFAULT FALSE,
    criado_em TIMESTAMP DEFAULT NOW() );