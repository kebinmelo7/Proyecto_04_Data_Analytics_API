from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from app.auth import USUARIO_DEMO, crear_token, verificar_password, verificar_token
from app.churn import predecir_churn
from app.database import ejecutar_query
from app.schemas import ClienteChurnRequest, LoginRequest

app = FastAPI(
    title="Data Analytics API",
    description="API que expone analisis de datos y prediccion de churn.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def estado():
    """Verifica que la API esta corriendo."""
    return {"status": "ok", "mensaje": "Data Analytics API funcionando"}


@app.post("/auth/login")
def login(credenciales: LoginRequest):
    """Autentica al usuario y devuelve un token JWT valido por 8 horas."""
    if credenciales.email != USUARIO_DEMO["email"] or not verificar_password(
        credenciales.password, USUARIO_DEMO["password_hash"]
    ):
        raise HTTPException(status_code=401, detail="Credenciales invalidas")

    token = crear_token(credenciales.email)
    return {"access_token": token, "token_type": "bearer", "usuario": USUARIO_DEMO["nombre"]}


@app.get("/analytics/kpis")
def obtener_kpis():
    """KPIs generales del negocio: ventas, utilidad, pedidos, margen."""
    resultado = ejecutar_query("SELECT * FROM vw_kpis_generales")
    return resultado[0] if resultado else {}


@app.get("/analytics/ventas-mensuales")
def obtener_ventas_mensuales():
    """Tendencia de ventas y utilidad mes a mes."""
    return ejecutar_query(
        "SELECT * FROM vw_ventas_mensuales ORDER BY order_year, order_month"
    )


@app.get("/analytics/ventas-categoria")
def obtener_ventas_categoria():
    """Ventas y utilidad por categoria y subcategoria."""
    return ejecutar_query("SELECT * FROM vw_ventas_categoria ORDER BY ventas DESC")


@app.get("/analytics/top-clientes")
def obtener_top_clientes(limite: int = 10, usuario: str = Depends(verificar_token)):
    """
    Top clientes por ventas. Endpoint PROTEGIDO: requiere token JWT,
    ya que expone informacion especifica de clientes.
    """
    return ejecutar_query(
        "SELECT * FROM vw_resumen_clientes ORDER BY ventas DESC LIMIT ?",
        (limite,),
    )


@app.post("/churn/predecir")
def predecir(datos: ClienteChurnRequest, usuario: str = Depends(verificar_token)):
    """
    Predice la probabilidad de que un cliente cancele el servicio.
    Endpoint PROTEGIDO: requiere token JWT.
    """
    return predecir_churn(datos.model_dump())