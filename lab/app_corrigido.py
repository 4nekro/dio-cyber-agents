""" mesma logica, agora com consulta parametrizada """

import sqlite3

conn = sqlite3.connect(":memory:")
conn.executescript("""
CREATE TABLE usuarios (usuario TEXT, senha TEXT);
INSERT INTO usuarios VALUES ('admin', 'importante123');
INSERT INTO usuarios VALUES ('teste', 'senha123');
""")


def login(usuario, senha):
    sql = "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?"
    return conn.execute(sql, (usuario, senha)).fetchone()


if __name__ == "__main__":
    u = input("usuario: ")
    s = input("senha: ")
    print("bem vindo" if login(u, s) else "credencial invalida")
