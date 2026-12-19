import logging
import sqlite3
from contextlib import closing

logger = logging.getLogger(__name__)


def fazer_login(usuario, senha):
    try:
        with closing(sqlite3.connect("banco_de_dados.db")) as conexao:
            resultado = conexao.execute(
                "SELECT 1 FROM usuarios "
                "WHERE username = ? AND password = ? LIMIT 1",
                (usuario, senha),
            ).fetchone()
    except sqlite3.Error:
        logger.exception("Erro ao autenticar usuário")
        return "Não foi possível autenticar."

    return "Acesso permitido!" if resultado else "Acesso negado!"