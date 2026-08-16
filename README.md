# Data Analytics API

[![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-API-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![JWT](https://img.shields.io/badge/Auth-JWT-000000?logo=jsonwebtokens&logoColor=white)]()
[![pytest](https://img.shields.io/badge/Tests-pytest-0A9EDC?logo=pytest&logoColor=white)]()
[![Render](https://img.shields.io/badge/API-Live%20on%20Render-46E3B7?logo=render&logoColor=white)]()
[![GitHub Pages](https://img.shields.io/badge/Frontend-GitHub%20Pages-181717?logo=github&logoColor=white)]()
[![Status](https://img.shields.io/badge/Status-Completado-37D67A)]()

API REST construida con **FastAPI** que expone, como servicio autenticado, dos proyectos previos del portafolio:

- El analisis de Business Intelligence de retail (Proyecto 2 - Python, SQL, Power BI, Streamlit)
- El modelo de prediccion de churn (Proyecto 3 - Machine Learning con scikit-learn)

Incluye un frontend propio (HTML, CSS, JavaScript, Bootstrap y Chart.js) que consume la API como cliente externo real, con su propio manejo de sesion y token JWT. Backend y frontend estan desplegados de forma independiente, tal como funcionaria en un entorno de produccion real.

---

## Demo en vivo

**[Abrir el panel interactivo](https://kebinmelo7.github.io/Proyecto_04_Data_Analytics_API/)**

**[Ver la documentacion interactiva de la API](https://proyecto-04-data-analytics-api.onrender.com/docs)**

> **Nota:** la API esta desplegada en la capa gratuita de Render, que "duerme" tras 15 minutos de inactividad. La primera peticion puede tardar 30-60 segundos en responder mientras el servidor arranca; despues de eso funciona con normalidad.

**Credenciales de prueba:**
```
Correo:      admin@analytics.com
Contrasena:  admin1234
```

---

## Por que este proyecto

Los proyectos anteriores del portafolio muestran, por separado: analisis descriptivo (Proyecto 1 y 2) y analisis predictivo (Proyecto 3). Este proyecto cierra el ciclo mostrando la habilidad de llevar ese trabajo a **produccion**: un servicio real y seguro, con su propio cliente externo, ambos desplegados de forma independiente y accesibles desde cualquier navegador - la diferencia entre "sabe analizar datos" y "sabe llevar el analisis de datos a un producto".

## Tecnologias

`Python` | `FastAPI` | `JWT (PyJWT)` | `bcrypt` | `SQLite` | `scikit-learn` | `pytest` | `HTML/CSS/JS` | `Bootstrap` | `Chart.js` | `Render` | `GitHub Pages`

## Arquitectura del despliegue

```
┌─────────────────────────┐         ┌──────────────────────────┐
│   Frontend               │         │   Backend                 │
│   GitHub Pages           │  fetch  │   Render                  │
│   (HTML/CSS/JS)          │ ──────► │   (FastAPI + JWT)         │
│   Cliente externo real   │  JSON   │   Servicio autenticado    │
└─────────────────────────┘         └──────────────────────────┘
```

Backend y frontend viven en servicios distintos y se comunican unicamente via HTTP/JSON, tal como lo harian en un entorno de produccion real - no es una app monolitica donde ambos corren juntos.

## Estructura del proyecto

```
Proyecto_04_Data_Analytics_API/
├── app/
│   ├── main.py               # Punto de entrada, arma la app y conecta las rutas
│   ├── config.py              # Configuracion (clave JWT desde variable de entorno, rutas de archivos)
│   ├── schemas.py             # Modelos Pydantic (validacion de requests/responses)
│   ├── auth.py                 # Login, hash de contraseñas (bcrypt), generacion y verificacion de JWT
│   ├── database.py             # Conexion y consultas a la base de datos
│   └── churn.py                 # Carga del modelo y logica de prediccion
├── docs/                        # Frontend, desplegado con GitHub Pages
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

## Instalacion y ejecucion local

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

La API queda disponible en `http://127.0.0.1:8000`. Para usar el frontend en local, abre `docs/index.html` directo en el navegador (con la API corriendo en paralelo), tras ajustar `API_URL` en `docs/js/app.js` a `http://127.0.0.1:8000`.

## Despliegue

| Componente | Servicio | Detalle |
|---|---|---|
| Backend (API) | [Render](https://render.com) | Build: `pip install -r requirements.txt` / Start: `uvicorn app.main:app --host 0.0.0.0 --port $PORT` |
| Frontend | [GitHub Pages](https://pages.github.com) | Desplegado desde la carpeta `docs/` de la rama `main` |
| Variables de entorno | Render Dashboard | `SECRET_KEY` configurada directamente en el panel de Render, nunca en el codigo |

## Documentacion interactiva

FastAPI genera automaticamente documentacion interactiva donde se puede probar cada endpoint en vivo:

```
https://proyecto-04-data-analytics-api.onrender.com/docs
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
- Clave secreta cargada desde variable de entorno, nunca escrita en el codigo fuente ni subida al repositorio
- Endpoints sensibles (datos de clientes, prediccion de modelo) protegidos con verificacion de token
- CORS configurado para permitir el consumo de la API desde el frontend desplegado por separado

## Proximos pasos

- [x] Desplegar la API en Render
- [x] Desplegar el frontend en GitHub Pages
- [ ] Agregar mas endpoints de analitica (geografia, descuentos)
- [ ] Configurar un servicio de "ping" periodico para reducir el tiempo de arranque en frio de la capa gratuita
