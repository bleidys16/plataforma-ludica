"""Páginas HTML de la aplicación."""

from pathlib import Path
from typing import Annotated, Literal

from fastapi import APIRouter, Form, Request, status
from fastapi.responses import FileResponse, HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

from app import proyecto
from app.modelos import Actividad, Docente, Nino
from app.rutas.dependencias import SesionDep
from app.servicios import actividades as servicio_actividades
from app.servicios import docentes as servicio_docentes
from app.servicios import mecanica
from app.servicios import ninos as servicio_ninos
from app.servicios import reporte as servicio_reporte

CARPETA_APP = Path(__file__).resolve().parent.parent
plantillas = Jinja2Templates(directory=CARPETA_APP / "templates")

router = APIRouter(include_in_schema=False)


@router.get("/", response_class=HTMLResponse)
def inicio(request: Request):
    return plantillas.TemplateResponse(
        request,
        "inicio.html",
        {
            "aprendiz": proyecto.APRENDIZ,
            "curso": proyecto.CURSO,
            "mecanica": proyecto.MECANICA,
            "version": proyecto.VERSION,
        },
    )


@router.get("/sw.js")
def service_worker():
    """El service worker se sirve desde la raíz para controlar todo el sitio."""
    return FileResponse(
        CARPETA_APP / "static" / "sw.js",
        media_type="application/javascript",
        headers={"Cache-Control": "no-cache"},
    )


@router.get("/entrar", response_class=HTMLResponse)
def entrar(request: Request):
    """Página con el campo del código de la clase."""
    return plantillas.TemplateResponse(request, "entrar.html", {"aviso": None})


@router.post("/entrar")
def enviar_codigo(codigo: Annotated[str, Form()]):
    """Lleva al niño a la elección de alias y avatar, con el código en mayúsculas."""
    return RedirectResponse(
        f"/entrar/{codigo.strip().upper()}", status_code=status.HTTP_303_SEE_OTHER
    )


def _formulario_de_codigo(request: Request, aviso: str):
    return plantillas.TemplateResponse(request, "entrar.html", {"aviso": aviso})


@router.get("/entrar/{codigo}", response_class=HTMLResponse)
def elegir(request: Request, codigo: str, sesion: SesionDep):
    """Página para elegir el alias y el avatar de la clase."""
    ninos = servicio_ninos.listar_ninos(sesion, codigo)
    if ninos is None:
        return _formulario_de_codigo(request, "No encontramos esa clase. Revisa el código.")
    return plantillas.TemplateResponse(
        request,
        "elegir.html",
        {"codigo": codigo.strip().upper(), "ninos": ninos, "avatares": servicio_ninos.AVATARES},
    )


@router.post("/entrar/{codigo}")
def confirmar_ingreso(
    request: Request,
    codigo: str,
    nino_id: Annotated[int, Form()],
    avatar: Annotated[
        Literal["colibri", "tortuga", "delfin", "jaguar", "buho", "rana"], Form()
    ],
    sesion: SesionDep,
):
    """Guarda el avatar, abre la sesión del niño y lo lleva al juego."""
    nino = servicio_ninos.registrar_ingreso(sesion, codigo, nino_id, avatar)
    if nino is None:
        return _formulario_de_codigo(request, "No encontramos esa clase. Revisa el código.")
    request.session["nino_id"] = nino.id
    return RedirectResponse("/juego", status_code=status.HTTP_303_SEE_OTHER)


def _nino_de_la_sesion(request: Request, sesion: SesionDep) -> Nino | None:
    nino_id = request.session.get("nino_id")
    return sesion.get(Nino, nino_id) if nino_id is not None else None


def _a_entrar() -> RedirectResponse:
    return RedirectResponse("/entrar", status_code=status.HTTP_303_SEE_OTHER)


@router.get("/juego", response_class=HTMLResponse)
def juego(request: Request, sesion: SesionDep):
    """Saludo, avatar y lista de actividades del niño que entró."""
    nino = _nino_de_la_sesion(request, sesion)
    if nino is None:
        return _a_entrar()
    return plantillas.TemplateResponse(
        request,
        "juego.html",
        {
            "nino": nino,
            "actividades": servicio_actividades.listar_actividades(sesion),
            "progreso": mecanica.progreso(sesion, nino.id),
        },
    )


@router.get("/juego/{actividad_id}", response_class=HTMLResponse)
def jugar(request: Request, actividad_id: int, sesion: SesionDep):
    """Página de una actividad; app/static/juego.js controla el juego."""
    nino = _nino_de_la_sesion(request, sesion)
    if nino is None:
        return _a_entrar()
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None:
        return RedirectResponse("/juego", status_code=status.HTTP_303_SEE_OTHER)
    return plantillas.TemplateResponse(
        request, "jugar.html", {"nino": nino, "actividad": actividad}
    )


@router.post("/salir")
def salir(request: Request):
    """Cierra la sesión del niño."""
    request.session.pop("nino_id", None)
    return _a_entrar()


@router.get("/docente/ingreso", response_class=HTMLResponse)
def docente_ingreso(request: Request):
    """Formulario de usuario y contraseña del docente."""
    return plantillas.TemplateResponse(request, "docente_ingreso.html", {"aviso": None})


@router.post("/docente/ingreso")
def docente_enviar(
    request: Request,
    usuario: Annotated[str, Form()],
    contrasena: Annotated[str, Form()],
    sesion: SesionDep,
):
    """Abre la sesión del docente y lo lleva al reporte; si los datos fallan, avisa."""
    docente = servicio_docentes.autenticar(sesion, usuario, contrasena)
    if docente is None:
        return plantillas.TemplateResponse(
            request,
            "docente_ingreso.html",
            {"aviso": "Usuario o contraseña incorrectos."},
            status_code=status.HTTP_401_UNAUTHORIZED,
        )
    request.session["docente_id"] = docente.id
    return RedirectResponse("/docente/reporte", status_code=status.HTTP_303_SEE_OTHER)


@router.get("/docente/reporte", response_class=HTMLResponse)
def docente_reporte(request: Request, sesion: SesionDep, alias: str | None = None):
    """Tabla del reporte de progreso; sin docente en la sesión, redirige al ingreso."""
    docente_id = request.session.get("docente_id")
    if docente_id is None or sesion.get(Docente, docente_id) is None:
        return RedirectResponse("/docente/ingreso", status_code=status.HTTP_303_SEE_OTHER)
    return plantillas.TemplateResponse(
        request,
        "reporte.html",
        {"filas": servicio_reporte.reporte_de_progreso(sesion, alias), "alias": alias},
    )


@router.post("/docente/salir")
def docente_salir(request: Request):
    """Cierra la sesión del docente."""
    request.session.pop("docente_id", None)
    return RedirectResponse("/docente/ingreso", status_code=status.HTTP_303_SEE_OTHER)
