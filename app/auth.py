from datetime import datetime, timedelta, timezone

import bcrypt
import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.config import ACCESS_TOKEN_EXPIRE_MINUTES, ALGORITHM, SECRET_KEY

security_scheme = HTTPBearer()


def hash_password(password_plano: str) -> str:
    return bcrypt.hashpw(password_plano.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")


def verificar_password(password_plano: str, password_hash: str) -> bool:
    return bcrypt.checkpw(password_plano.encode("utf-8"), password_hash.encode("utf-8"))


# Usuario "sembrado" en memoria, equivalente al seeder de administrador
# que usaste en el proyecto SIHOS. En un proyecto real, esto viviria
# en una tabla de usuarios dentro de la base de datos.
USUARIO_DEMO = {
    "email": "admin@analytics.com",
    "nombre": "Administrador",
    "password_hash": hash_password("admin1234"),
}


def crear_token(email: str) -> str:
    expira = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    payload = {"sub": email, "exp": expira}
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


def verificar_token(
    credenciales: HTTPAuthorizationCredentials = Depends(security_scheme),
) -> str:
    """
    Dependencia de FastAPI que protege un endpoint: se ejecuta antes del
    codigo del endpoint y verifica el token JWT recibido en el header
    Authorization: Bearer <token>. Equivalente al AuthMiddleware.php de SIHOS.
    """
    token = credenciales.credentials
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email: str = payload.get("sub")
        if email is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Token invalido: no contiene usuario",
            )
        return email
    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="El token ha expirado, inicia sesion de nuevo",
        )
    except jwt.InvalidTokenError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token invalido",
        )