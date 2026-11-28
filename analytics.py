import sqlite3

def executar_relatorios():
    conn = sqlite3.connect("atendimentos.db")
    cursor = conn.cursor()

    with open("queries.sql", "r", encoding="utf-8") as f:
        conteudo_sql = f.read()

    queries = [q.strip() for q in conteudo_sql.split(";") if q.strip()]

    for i, query in enumerate(queries, 1):
        print(f"\n==================== RELATÓRIO {i} ====================")
        cursor.execute(query)
        colunas = [desc[0] for desc in cursor.description]
        print(" | ".join(colunas))
        print("-" * 55)
        for linha in cursor.fetchall():
            print(" | ".join(map(str, linha)))

    conn.close()

if __name__ == "__main__":
    executar_relatorios()