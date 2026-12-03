---
version: 1
slug: "app-src-index-template-html"
primary_target: "app/src/index.template.html"
related_targets: []
---

# Surface: app jPique (todas las pestañas)

Modo: Operate. Público, tareas y restricciones: ver PRODUCT.md.
Alcance: rediseño visual de toda la app (Hoy, Mareas, Especies, Capturas, Tips, Normas). Funciones, textos y datos se mantienen.
Referencias de calidad elegidas por el usuario: Apple Tiempo, Windy, Surfline, Fishbrain.
Boceto elegido: .impeccable/mocks/decision/canon.html

## Direction contract

THESIS: La app de mareas y pesca hecha como la mejor de su categoría: el dato del día primero y todo lo demás ordenado y limpio. Rechaza el tablero oscuro de cajitas con íconos en círculo, pastillas de colores y etiquetas en mayúsculas.

OWN-WORLD: Modo claro: fondo #f8fafc, tarjetas blancas con borde #e2e8f0 y radio 14, tinta pizarra #0f172a, gris #64748b. Un solo azul mar #0e7490 para selección, acción y la curva de marea; ámbar, rojo y verde solo cuando significan estado. Modo oscuro equivalente en azul noche. Fuente del sistema, cifras grandes y tabulares, etiquetas en tipo oración.

STORY: El pescador abre la app, ve el veredicto del día y las tres cifras clave del lugar, cambia de día u hora, y baja a mareas, peces y normas sin aprender nada nuevo.

FIRST VIEWPORT: Barra superior con marca y selector de lugar; título del lugar y región debajo; tira de días; tarjeta «Estado del mar» con el veredicto grande y ola, viento y temperatura en tres celdas; luego la marea; barra de pestañas fija abajo con la pestaña activa en azul mar. Movimiento: transiciones de 150 a 200 ms con salida suave, sin rebote, desactivadas con reduced-motion. Interacción propia: la curva de marea marca la hora actual.

FORM: canon, el estándar de la categoría elegido por el usuario (fuera de la lista propia). seed: e95ae80930d174fb

FINISH: unreviewed and undocumented is unfinished; this build ends with the finish review, the verdict, DESIGN.md, and every shipping raster carrying its provenance
