import sqlite3

def criar_banco():
    conn = sqlite3.connect("atendimentos.db")
    cursor = conn.cursor()

    cursor.executescript("""
    DROP TABLE IF EXISTS tickets;
    DROP TABLE IF EXISTS clientes;

    CREATE TABLE clientes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        plano TEXT NOT NULL,
        data_cadastro DATE NOT NULL
    );

    CREATE TABLE tickets (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        cliente_id INTEGER NOT NULL,
        canal TEXT NOT NULL,
        resolvido_por_bot BOOLEAN NOT NULL,
        nota_csat INTEGER,
        tempo_resposta_seg INTEGER NOT NULL,
        FOREIGN KEY (cliente_id) REFERENCES clientes(id)
    );

    INSERT INTO clientes (nome, plano, data_cadastro) VALUES
    ('Empresa Alpha', 'Enterprise', '2025-03-10'),
    ('Loja Beta', 'Pro', '2025-07-22'),
    ('Startup Gama', 'Starter', '2026-01-15'),
    ('Comércio Delta', 'Enterprise', '2024-11-05'),
    ('Clínica Épsilon', 'Pro', '2026-02-18');

    INSERT INTO tickets (cliente_id, canal, resolvido_por_bot, nota_csat, tempo_resposta_seg) VALUES
    (1, 'WhatsApp', 1, 5, 3),
    (1, 'WhatsApp', 0, 4, 180),
    (1, 'Instagram', 1, 5, 4),
    (2, 'Instagram', 1, 5, 3),
    (2, 'WhatsApp', 1, 2, 5),
    (3, 'Webchat', 0, 3, 240),
    (4, 'WhatsApp', 1, 5, 2),
    (4, 'WhatsApp', 1, 4, 4),
    (4, 'Webchat', 0, 5, 120),
    (5, 'Instagram', 1, 4, 3);
    """)

    conn.commit()
    conn.close()
    print("Banco de dados 'atendimentos.db' criado e populado com sucesso!")

if __name__ == "__main__":
    criar_banco()