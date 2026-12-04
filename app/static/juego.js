// Pantalla de juego: el navegador solo muestra preguntas y envía respuestas.
// La revisión de cada respuesta la hace el servidor.
(function () {
  const raiz = document.getElementById("juego");
  if (!raiz) return;
  const actividadId = raiz.dataset.actividad;
  const enunciado = document.getElementById("enunciado");
  const opciones = document.getElementById("opciones");
  const retro = document.getElementById("retroalimentacion");
  const siguiente = document.getElementById("siguiente");
  const progreso = document.getElementById("progreso");

  let preguntas = [];
  let indice = 0;
  let aciertos = 0;
  const inicio = Date.now();

  async function pedir(ruta, cuerpo) {
    const respuesta = await fetch(ruta, {
      method: cuerpo ? "POST" : "GET",
      headers: { "Content-Type": "application/json" },
      body: cuerpo ? JSON.stringify(cuerpo) : undefined,
    });
    if (respuesta.status === 401) {
      window.location.href = "/entrar";
      return null;
    }
    return respuesta.json();
  }

  function mostrarPregunta() {
    const pregunta = preguntas[indice];
    progreso.textContent = "Pregunta " + (indice + 1) + " de " + preguntas.length;
    enunciado.textContent = pregunta.enunciado;
    retro.textContent = "";
    siguiente.hidden = true;
    opciones.replaceChildren();
    pregunta.opciones.forEach(function (texto) {
      const boton = document.createElement("button");
      boton.type = "button";
      boton.className = "boton";
      boton.textContent = texto;
      boton.addEventListener("click", function () { responder(pregunta, texto); });
      opciones.appendChild(boton);
    });
  }

  async function responder(pregunta, texto) {
    opciones.querySelectorAll("button").forEach(function (b) { b.disabled = true; });
    const resultado = await pedir("/api/actividades/" + actividadId + "/respuestas", {
      pregunta_id: pregunta.id,
      respuesta: texto,
    });
    if (!resultado) return;
    if (resultado.correcta) {
      aciertos += 1;
      retro.textContent = "¡Muy bien!";
    } else {
      retro.textContent = "La respuesta correcta era: " + resultado.respuesta_correcta;
    }
    siguiente.textContent = indice + 1 < preguntas.length ? "Siguiente" : "Terminar";
    siguiente.hidden = false;
  }

  async function terminar() {
    const duracion = Math.round((Date.now() - inicio) / 1000);
    const intento = await pedir("/api/intentos", {
      actividad_id: Number(actividadId),
      aciertos: aciertos,
      total: preguntas.length,
      duracion_segundos: duracion,
    });
    if (!intento) return;
    enunciado.textContent = "¡Terminaste!";
    opciones.replaceChildren();
    retro.textContent = "Acertaste " + intento.aciertos + " de " + intento.total + ". " +
      "★".repeat(intento.estrellas);
    siguiente.hidden = true;
    progreso.textContent = "";
  }

  siguiente.addEventListener("click", function () {
    indice += 1;
    if (indice < preguntas.length) mostrarPregunta();
    else terminar();
  });

  pedir("/api/actividades/" + actividadId + "/jugar").then(function (actividad) {
    if (!actividad) return;
    preguntas = actividad.preguntas;
    mostrarPregunta();
  });
})();
