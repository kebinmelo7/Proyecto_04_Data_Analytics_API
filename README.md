# Data Analytics API

[![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-API-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![JWT](https://img.shields.io/badge/Auth-JWT-000000?logo=jsonwebtokens&logoColor=white)]()
[![pytest](https://img.shields.io/badge/Tests-pytest-0A9EDC?logo=pytest&logoColor=white)]()
[![Status](https://img.shields.io/badge/Status-Completado-37D67A)]()

API REST construida con **FastAPI** que expone, como servicio autenticado, dos proyectos previos del portafolio:

- El analisis de Business Intelligence de retail (Proyecto 2 - Python, SQL, Power BI, Streamlit)
- El modelo de prediccion de churn (Proyecto 3 - Machine Learning con scikit-learn)

Incluye ademas un frontend propio (HTML, CSS, JavaScript, Bootstrap y Chart.js) que consume la API como cliente externo, con su propio manejo de sesion y token JWT.

## Por que este proyecto

Los proyectos anteriores del portafolio muestran, por separado: analisis descriptivo (Proyecto 1 y 2) y analisis predictivo (Proyecto 3). Este proyecto cierra el ciclo mostrando la habilidad de llevar ese trabajo a **produccion**: un servicio real y seguro que otros sistemas pueden consumir - la diferencia entre "sabe analizar datos" y "sabe llevar el analisis de datos a un producto".

## Tecnologias

`Python` | `FastAPI` | `JWT (PyJWT)` | `bcrypt` | `SQLite` | `scikit-learn` | `pytest` | `HTML/CSS/JS` | `Bootstrap` | `Chart.js`

## Estructura del proyecto

```
Proyecto_04_Data_Analytics_API/
├── app/
│   ├── main.py               # Punto de entrada, arma la app y conecta las rutas
│   ├── config.py              # Configuracion (clave JWT desde .env, rutas de archivos)
│   ├── schemas.py             # Modelos Pydantic (validacion de requests/responses)
│   ├── auth.py                 # Login, hash de contraseñas, generacion y verificacion de JWT
│   ├── database.py             # Conexion y consultas a la base de datos
│   └── churn.py                 # Carga del modelo y logica de prediccion
├── frontend/
│   ├── index.html               # Panel: login, KPIs, grafico de ventas, formulario de churn
│   ├── css/style.css
│   └── js/app.js                 # Consume la API via fetch, maneja el token JWT
├── tests/
│   └── test_api.py               # Pruebas automatizadas con pytest
├── data/
│   └── superstore.db             # Base de datos del Proyecto 2 (tabla + 5 vistas)
├── models/
│   └── modelo_churn.pkl          # Modelo entrenado en el Proyecto 3
├── requirements.txt
├── .env                           # Variables de entorno (no se sube al repositorio)
└── .gitignore
```

## Instalacion y ejecucion

```bash
# 1. Crear entorno virtual e instalar dependencias
python -m venv .venv
.venv\Scripts\activate        # Windows
pip install -r requirements.txt

# 2. Crear el archivo .env en la raiz del proyecto con:
#    SECRET_KEY=tu_clave_secreta_aqui

# 3. Correr el servidor de desarrollo
uvicorn app.main:app --reload
```

La API queda disponible en `http://127.0.0.1:8000`.

Para usar el frontend, abre `frontend/index.html` directo en el navegador (con la API corriendo en paralelo).

## Documentacion interactiva

FastAPI genera automaticamente documentacion interactiva donde se puede probar cada endpoint en vivo:

```
http://127.0.0.1:8000/docs
```

## Credenciales de prueba

```
Correo:      admin@analytics.com
Contrasena:  admin1234
```

## Endpoints

| Metodo | Ruta | Protegido con JWT | Descripcion |
|---|---|---|---|
| POST | `/auth/login` | No | Inicia sesion, devuelve un token JWT |
| GET | `/analytics/kpis` | No | KPIs generales del negocio |
| GET | `/analytics/ventas-mensuales` | No | Tendencia de ventas y utilidad mes a mes |
| GET | `/analytics/ventas-categoria` | No | Ventas y utilidad por categoria/subcategoria |
| GET | `/analytics/top-clientes` | Si | Top clientes por ventas |
| POST | `/churn/predecir` | Si | Predice la probabilidad de churn de un cliente |

Las rutas protegidas requieren el header `Authorization: Bearer <token>`.

## Pruebas automatizadas

```bash
python -m pytest
```

6 pruebas cubriendo: estado de la API, login exitoso/fallido, endpoint publico, y endpoint protegido con y sin token.

## Seguridad

- Contraseñas hasheadas con `bcrypt`, nunca almacenadas en texto plano
- Autenticacion mediante JWT con expiracion de 8 horas
- Clave secreta cargada desde variable de entorno (`.env`), no escrita en el codigo fuente
- Endpoints sensibles (datos de clientes, prediccion de modelo) protegidos con verificacion de token

## Proximos pasos

- [ ] Desplegar la API en un servicio como Render o Railway para tener un link publico en vivo
- [ ] Agregar mas endpoints de analitica (geografia, descuentos)
