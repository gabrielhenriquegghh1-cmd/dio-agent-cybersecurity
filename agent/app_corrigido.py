import hashlib
import hmac
import os
import sqlite3
from contextlib import closing

DB_PATH = "banco_de_dados.db"

# Parâmetros do scrypt. Ajuste conforme o hardware e a carga; nunca use valores baixos.
SCRYPT_N = 2 ** 14
SCRYPT_R = 8
SCRYPT_P = 1
DK_LEN = 32


def _gerar_hash(senha: str) -> str:
    """Gera 'salt_hex$hash_hex'. Use no registro/migração, não no caminho de login."""
    salt = os.urandom(16)
    digest = hashlib.scrypt(
        senha.encode("utf-8"),
        salt=salt,
        n=SCRYPT_N,
        r=SCRYPT_R,
        p=SCRYPT_P,
        dklen=DK_LEN,
    )
    return f"{salt.hex()}${digest.hex()}"


def _verificar_hash(senha: str, registro: str) -> bool:
    try:
        salt_hex, digest_hex = registro.split("$", 1)
        salt = bytes.fromhex(salt_hex)
        esperado = bytes.fromhex(digest_hex)
    except (AttributeError, ValueError):
        return False

    calculado = hashlib.scrypt(
        senha.encode("utf-8"),
        salt=salt,
        n=SCRYPT_N,
        r=SCRYPT_R,
        p=SCRYPT_P,
        dklen=len(esperado),
    )
    return hmac.compare_digest(calculado, esperado)


def fazer_login(usuario: str, senha: str) -> str:
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Acesso Negado."

    with closing(sqlite3.connect(DB_PATH)) as conexao:
        cursor = conexao.cursor()
        cursor.execute(
            "SELECT senha_hash FROM usuarios WHERE username = ? LIMIT 1",
            (usuario,),
        )
        registro = cursor.fetchone()

    if registro is None:
        return "Acesso Negado."

    if _verificar_hash(senha, registro[0]):
        return "Acesso Permitido!"
    return "Acesso Negado."