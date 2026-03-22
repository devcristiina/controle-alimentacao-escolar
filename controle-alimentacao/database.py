import sqlite3
from datetime import date


def init_db():
    conn = sqlite3.connect('escola.db')
    cursor = conn.cursor()

    # Tabela de turmas
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS turmas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            serie TEXT NOT NULL,
            turno TEXT NOT NULL,
            total_alunos INTEGER NOT NULL
        )
    ''')

    # Tabela de presença diária
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS presenca (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            data TEXT NOT NULL,
            turma_id INTEGER NOT NULL,
            presentes INTEGER NOT NULL,
            ausentes INTEGER NOT NULL,
            FOREIGN KEY (turma_id) REFERENCES turmas (id)
        )
    ''')

    # Tabela de configurações dos alimentos
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS alimentos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            quantidade_por_aluno REAL NOT NULL,
            unidade TEXT NOT NULL
        )
    ''')

    # Inserir dados de exemplo se estiver vazio
    cursor.execute("SELECT COUNT(*) FROM turmas")
    if cursor.fetchone()[0] == 0:
        # Turmas de exemplo
        turmas_exemplo = [
            ('1º Ano A', '1º Ano', 'Manhã', 35),
            ('1º Ano B', '1º Ano', 'Manhã', 32),
            ('2º Ano A', '2º Ano', 'Manhã', 30),
            ('2º Ano B', '2º Ano', 'Manhã', 28),
            ('3º Ano A', '3º Ano', 'Manhã', 33),
            ('3º Ano B', '3º Ano', 'Manhã', 31),
            ('1º Ano A', '1º Ano', 'Tarde', 29),
            ('2º Ano A', '2º Ano', 'Tarde', 27),
        ]
        cursor.executemany("INSERT INTO turmas (nome, serie, turno, total_alunos) VALUES (?, ?, ?, ?)", turmas_exemplo)

        # Alimentos de exemplo (gramas por aluno)
        alimentos_exemplo = [
            ('Arroz', 90, 'gramas'),
            ('Feijão', 70, 'gramas'),
            ('Carne', 100, 'gramas'),
            ('Salada', 50, 'gramas'),
            ('Suco', 200, 'ml'),
        ]
        cursor.executemany("INSERT INTO alimentos (nome, quantidade_por_aluno, unidade) VALUES (?, ?, ?)",
                           alimentos_exemplo)

    conn.commit()
    conn.close()


def get_turmas():
    conn = sqlite3.connect('escola.db')
    cursor = conn.cursor()
    cursor.execute("SELECT id, nome, serie, turno, total_alunos FROM turmas ORDER BY turno, serie")
    turmas = cursor.fetchall()
    conn.close()
    return turmas


def registrar_presenca(data, turma_id, presentes, ausentes):
    conn = sqlite3.connect('escola.db')
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO presenca (data, turma_id, presentes, ausentes)
        VALUES (?, ?, ?, ?)
    ''', (data, turma_id, presentes, ausentes))
    conn.commit()
    conn.close()


def get_presenca_dia(data):
    conn = sqlite3.connect('escola.db')
    cursor = conn.cursor()
    cursor.execute('''
        SELECT t.nome, p.presentes, p.ausentes, t.total_alunos
        FROM presenca p
        JOIN turmas t ON p.turma_id = t.id
        WHERE p.data = ?
    ''', (data,))
    registros = cursor.fetchall()
    conn.close()
    return registros


def get_alimentos():
    conn = sqlite3.connect('escola.db')
    cursor = conn.cursor()
    cursor.execute("SELECT nome, quantidade_por_aluno, unidade FROM alimentos")
    alimentos = cursor.fetchall()
    conn.close()
    return alimentos