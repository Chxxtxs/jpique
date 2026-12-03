---
name: jPique
description: Mareas, pronóstico y normas de pesca recreativa en Chile, con el dato del día primero.
colors:
  bg: "#f8fafc"
  surface: "#ffffff"
  line: "#e2e8f0"
  fg: "#0f172a"
  muted: "#64748b"
  accent: "#0e7490"
  accent-soft: "#e0f2f6"
  on-accent: "#ffffff"
  ok: "#15803d"
  ok-soft: "#dcfce7"
  warn: "#b45309"
  warn-soft: "#fef3c7"
  bad: "#b91c1c"
  bad-soft: "#fee2e2"
  moon: "#ece4c3"
  bg-dark: "#0b1220"
  surface-dark: "#111a2b"
  line-dark: "#1f2a3d"
  fg-dark: "#e5ebf3"
  muted-dark: "#94a3b8"
  accent-dark: "#2bb3c9"
  accent-soft-dark: "#0f2e36"
  on-accent-dark: "#0b1220"
  ok-dark: "#4ade80"
  ok-soft-dark: "#0f2e1d"
  warn-dark: "#fbbf24"
  warn-soft-dark: "#33270b"
  bad-dark: "#f87171"
  bad-soft-dark: "#3a1416"
typography:
  display:
    fontFamily: "system-ui, -apple-system, Segoe UI, Roboto, Helvetica Neue, Arial, sans-serif"
    fontSize: "30px"
    fontWeight: 700
    lineHeight: 1.1
    letterSpacing: "-0.025em"
  metric:
    fontFamily: "system-ui, -apple-system, Segoe UI, Roboto, Helvetica Neue, Arial, sans-serif"
    fontSize: "28px"
    fontWeight: 700
    lineHeight: 1.15
    letterSpacing: "-0.01em"
    fontFeature: "tnum"
  metric-sm:
    fontFamily: "system-ui, -apple-system, Segoe UI, Roboto, Helvetica Neue, Arial, sans-serif"
    fontSize: "20px"
    fontWeight: 700
    lineHeight: 1.15
    letterSpacing: "-0.01em"
    fontFeature: "tnum"
  headline:
    fontFamily: "system-ui, -apple-system, Segoe UI, Roboto, Helvetica Neue, Arial, sans-serif"
    fontSize: "22px"
    fontWeight: 700
    lineHeight: 1.1
    letterSpacing: "-0.02em"
  title:
    fontFamily: "system-ui, -apple-system, Segoe UI, Roboto, Helvetica Neue, Arial, sans-serif"
    fontSize: "16px"
    fontWeight: 600
    letterSpacing: "-0.01em"
  body:
    fontFamily: "system-ui, -apple-system, Segoe UI, Roboto, Helvetica Neue, Arial, sans-serif"
    fontSize: "15px"
    fontWeight: 400
    lineHeight: 1.5
  label:
    fontFamily: "system-ui, -apple-system, Segoe UI, Roboto, Helvetica Neue, Arial, sans-serif"
    fontSize: "13px"
    fontWeight: 500
    lineHeight: 1.5
  caption:
    fontFamily: "system-ui, -apple-system, Segoe UI, Roboto, Helvetica Neue, Arial, sans-serif"
    fontSize: "12px"
    fontWeight: 400
rounded:
  sm: "10px"
  md: "14px"
  pill: "999px"
spacing:
  xs: "6px"
  sm: "8px"
  md: "12px"
  lg: "16px"
  section: "28px"
components:
  card:
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.md}"
    padding: "16px"
  list-row:
    textColor: "{colors.fg}"
    padding: "12px 14px"
  metric-cell:
    backgroundColor: "{colors.bg}"
    textColor: "{colors.fg}"
    typography: "{typography.metric}"
    rounded: "{rounded.sm}"
    padding: "10px 12px"
  metric-cell-sm:
    backgroundColor: "{colors.bg}"
    textColor: "{colors.fg}"
    typography: "{typography.metric-sm}"
    rounded: "{rounded.sm}"
    padding: "10px 12px"
  day-button:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.fg}"
    rounded: "{rounded.sm}"
    padding: "7px 12px"
  day-button-selected:
    backgroundColor: "{colors.accent}"
    textColor: "{colors.on-accent}"
    rounded: "{rounded.sm}"
    padding: "7px 12px"
  segmented:
    backgroundColor: "{colors.line}"
    textColor: "{colors.muted}"
    rounded: "{rounded.sm}"
    padding: "3px"
  segmented-selected:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.fg}"
    rounded: "8px"
    padding: "6px 14px"
  chip-ok:
    backgroundColor: "{colors.ok-soft}"
    textColor: "{colors.ok}"
    rounded: "{rounded.pill}"
    padding: "3px 10px"
  chip-warn:
    backgroundColor: "{colors.warn-soft}"
    textColor: "{colors.warn}"
    rounded: "{rounded.pill}"
    padding: "3px 10px"
  chip-bad:
    backgroundColor: "{colors.bad-soft}"
    textColor: "{colors.bad}"
    rounded: "{rounded.pill}"
    padding: "3px 10px"
  button-secondary:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.fg}"
    rounded: "{rounded.sm}"
    padding: "7px 14px 7px 10px"
  tab-bar:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.muted}"
  tab-active:
    textColor: "{colors.accent}"
---

# Design System: jPique

## Overview

**Creative North Star: "El parte del día"**

jPique se ve como la mejor app de su categoría (Apple Weather, Windy, Surfline, Fishbrain): el veredicto del día y las cifras clave arriba, y todo lo demás ordenado en tarjetas blancas y listas limpias. Es una sola columna de teléfono, clara por defecto, con un modo oscuro equivalente en azul noche. La densidad es media: cada tarjeta responde una pregunta (¿cómo está el mar?, ¿cuándo sube la marea?, ¿qué puedo llevarme?) y nada compite con la cifra.

El sistema es deliberadamente de estándar de categoría. La personalidad la ponen el azul mar, que marca selección, acción y la curva de marea, y la escala de cifras grandes y tabulares. Los colores de estado (verde, ámbar, rojo) aparecen solo cuando significan algo. Rechaza el tablero oscuro de cajitas con íconos en círculo, pastillas de colores y etiquetas en mayúsculas que reemplazó.

**Key Characteristics:**
- Claro por defecto; oscuro equivalente en azul noche, con los mismos roles.
- Un solo acento, el azul mar; el estado lleva su propio color y nunca decora.
- Fuente del sistema; cifras grandes, en negrita y con números tabulares.
- Etiquetas en tipo oración, en gris, nunca en mayúsculas.
- Tarjetas planas con borde de 1px; casi sin sombras.
- Movimiento corto (150 a 200 ms), con salida suave y sin rebote.

## Colors

Pizarra fría sobre blanco, con un único azul mar y tres colores de estado reservados.

### Primary
- **Azul Mar** (accent): selección (día activo, pestaña activa, puntos del carrusel), acción (enlaces, «Tabla de 7 días», íconos de acción), la curva y el área de la marea, y la marca de «ahora». En oscuro sube a un cian luminoso (accent-dark) para mantener contraste.
- **Espuma** (accent-soft): fondo de avisos informativos, de selección de texto y de huecos de foto.
- **Tinta sobre acento** (on-accent): texto sobre el azul mar; blanco en claro y azul noche en oscuro, porque el cian oscuro no sostiene texto blanco.

### Secondary (estado)
- **Verde Permitido** (ok / ok-soft): especie que se puede pescar, mar en buen estado, licencia vigente, pronóstico en vivo.
- **Ámbar Cuidado** (warn / warn-soft): devolución obligatoria, mar regular, avisos de precisión.
- **Rojo Veda** (bad / bad-soft): veda, mar malo, licencia vencida, acción destructiva.

### Neutral
- **Niebla** (bg): fondo de la app, de las celdas de métricas y del hover de filas.
- **Blanco Tarjeta** (surface): tarjetas, listas, barra de pestañas y controles.
- **Borde Pizarra** (line): bordes de 1px, divisores de filas, pista del control segmentado, franja de noche en la curva.
- **Tinta Pizarra** (fg): todo el texto principal y las cifras.
- **Gris Pizarra** (muted): etiquetas, subtítulos de cifras, ejes, pestañas inactivas, chevrones.
- **Luna** (moon): la cara iluminada del dibujo lunar; el mismo tono en ambos temas.

### Named Rules
**The Un Solo Azul Rule.** El azul mar es el único color de marca. Selección, acción y marea lo comparten; no se agrega un segundo acento.

**The El Color Es Estado Rule.** Verde, ámbar y rojo solo aparecen cuando el dato significa permitido, cuidado o prohibido. Ámbar no es «color de bajamar» ni decoración.

## Typography

**Display Font:** fuente del sistema (system-ui, -apple-system, Segoe UI, Roboto)
**Body Font:** la misma
**Label/Mono Font:** la misma, con números tabulares para las cifras

**Character:** Una sola familia del sistema, como en las apps nativas de la categoría. La jerarquía se arma con tamaño, peso y color, no con familias.

### Hierarchy
- **Display** (700, 30px, 1.1, -0.025em): el nombre del lugar (h1 del encabezado) y el veredicto del estado del mar. Las fichas usan h1 a 28px.
- **Métrica** (700, 28px, 1.15, tabular): reservada para las cifras del estado del mar (ola, viento, temperatura) y los totales de capturas.
- **Métrica secundaria** (700, 20px, 1.15, tabular): cifras de apoyo en celdas de métricas, como luz de la noche, salida y puesta de la luna.
- **Headline** (700, 22px, -0.02em): títulos de sección grandes y el valor mediano (fase lunar, «Pleamar en 2 h», nivel de actividad).
- **Title** (600, 16px): títulos de bloque como «¿Qué puedo llevarme hoy?»; nombres de especie en tarjetas (700, 16px).
- **Body** (400, 15px, 1.5): texto general; filas a 15px con subtítulo a 13px gris.
- **Label** (500, 13px, gris): el nombre de cada tarjeta («Estado del mar ahora», «Marea de hoy», «Luna») y las etiquetas de campos y datos. Tipo oración.
- **Caption** (400, 12px, gris): subtítulos de métricas, insignia de datos, pestañas (11px), créditos.

### Named Rules
**The Cifra Manda Rule.** En una tarjeta de datos la cifra es lo más grande; su nombre va arriba, chico y gris, y su unidad o detalle abajo, en gris.

**The Tipo Oración Rule.** Ninguna etiqueta va en mayúsculas ni con espaciado ancho.

## Layout

Una columna tipo teléfono de 520px como máximo, centrada, con 16px de margen lateral y espacio inferior para la barra de pestañas fija (84px más el área segura). Las secciones de una vista se separan 28px; los elementos dentro de una tarjeta, 12px; las celdas de métricas, 8px. El encabezado es pegajoso y respeta el área segura superior del teléfono.

Orden fijo de la vista Hoy: barra con marca y selector de lugar; nombre del lugar con tipo y región debajo; tira de días con desplazamiento horizontal; tarjeta de estado del mar con selector de hora y tres métricas; marea; actividad; luna; especies.

Las métricas son una grilla de tres columnas alineadas con subgrid (nombre, cifra y detalle en la misma fila aunque un nombre ocupe dos líneas). Bajo 360px la grilla de especies pasa a una columna y las métricas a dos.

## Elevation & Depth

Plano. La profundidad viene del contraste entre el fondo niebla y las tarjetas blancas con borde de 1px, no de sombras. En oscuro, lo mismo con azul noche y superficie un tono más clara.

### Shadow Vocabulary
- **Segmento elegido** (`box-shadow: 0 1px 3px rgba(15, 23, 42, .12)`): única sombra del sistema; levanta la opción activa del control segmentado sobre su pista.

### Named Rules
**The Plano Por Defecto Rule.** Las superficies no llevan sombra. La única excepción es el segmento elegido.

## Shapes

Esquinas suaves en dos tamaños: 14px para tarjetas, listas, fotos y avisos; 10px para controles (selector de lugar, días, segmentos, botones, campos, miniaturas y celdas de métricas). Las pastillas de estado son redondas del todo. Los bordes son siempre de 1px en el color de borde.

## Components

### Tarjeta
Blanca, con borde de 1px, radio 14px y 16px de relleno. Abre con su nombre en Label gris y luego la cifra o el veredicto. Una tarjeta nunca contiene otra tarjeta: las celdas de métricas dentro de ella son zonas en tono niebla sin borde.

### Lista y fila
La lista es una tarjeta sin relleno con filas separadas por líneas de 1px. Cada fila: miniatura o ícono opcional (44px, radio 10px), título en 600 con subtítulo gris de una línea, y a la derecha una pastilla de estado o un chevron. Hover: fondo niebla. La variante plana (sin borde ni fondo, filas sin relleno lateral) vive dentro de una tarjeta.

### Pastilla de estado (chip)
12.5px, 600, relleno de 3px por 10px, totalmente redonda, texto en el color de estado sobre su tono suave. Solo para estado: permitido, devolver, veda, «Por viento», licencia vigente o vencida. Si no cabe, el texto baja de línea dentro de la pastilla.

### Tira de días
Botones de 54px de ancho mínimo con el día abreviado arriba (12px gris) y el número abajo (700, 17px, tabular). El día elegido se llena de azul mar con texto en on-accent. Se desplaza en horizontal sin barra visible.

### Control segmentado
Pista en color borde con 3px de relleno; opciones en gris 13.5px. La opción elegida pasa a blanco con texto tinta y la única sombra del sistema. Se usa para la hora (Ahora, 06:00 a 21:00) y para Mar / Agua dulce.

### Métricas
Tres celdas de tono niebla, radio 10px: nombre (12px gris), cifra, detalle (12px gris). En el estado del mar (ola, viento, temperatura; en agua dulce, luz) la cifra va en Métrica de 28px. En tarjetas secundarias como Luna se usa la variante chica, con la cifra en Métrica secundaria de 20px, para que no compita con el estado del mar.

### Barra de pestañas
Fija abajo, blanca con borde superior, seis pestañas con ícono de trazo e etiqueta de 11px. Inactiva en gris; activa en azul mar y 600.

### Curva de marea (componente distintivo)
SVG de 340 por 160: línea de 2px en azul mar con área al 14%, franjas de noche en color borde al 45%, guías punteadas y la línea del nivel medio continua, ejes en 11px gris. Pleamares y bajamares son círculos huecos con la hora; la hora actual es una línea vertical en azul mar con la palabra «ahora». Debajo, los extremos del día en una fila de texto (tipo, hora tabular, altura gris); los ya pasados en gris.

### Botón secundario y volver
Blanco, borde de 1px, radio 10px, 500. «Volver» lleva un chevron izquierdo SVG de trazo. Las filas que navegan terminan en un chevron derecho SVG de 18px en gris.

### Avisos (callout)
Bloque sin borde, radio 14px, relleno de 12px por 14px, en el tono suave del estado (info en espuma, warn, bad). El texto va en tinta, con la primera frase en negrita.

### Campos
Clase de búsqueda: blanco, borde de 1px, radio 10px, 16px de letra para que iOS no haga zoom. Foco: contorno de 2px en azul mar.

## Do's and Don'ts

### Do:
- **Do** abrir cada tarjeta de datos con su nombre en Label gris (13px, 500) y la cifra debajo en Display o Métrica.
- **Do** usar números tabulares en toda cifra, hora o altura.
- **Do** marcar la selección con azul mar lleno y texto on-accent (días) o con azul mar en el texto (pestañas).
- **Do** usar chevrones SVG de trazo (18px, gris) como señal de que una fila o enlace lleva a otra vista.
- **Do** mantener las transiciones entre 150 y 200 ms con `cubic-bezier(.16, 1, .3, 1)` o ease-out, sin rebote, y apagarlas con reduced-motion.
- **Do** dar a cada color de estado su pareja suave (ok/ok-soft, warn/warn-soft, bad/bad-soft) y usarla igual en ambos temas.

### Don't:
- **Don't** poner etiquetas sobre el título (kickers o eyebrows): en encabezados y fichas el h1 va primero y la etiqueta (tipo y región, carpeta, «Juego», «Lugar de pesca») va debajo.
- **Don't** usar la Métrica de 28px fuera de las cifras del estado del mar y los totales; las demás celdas usan la de 20px.
- **Don't** anidar tarjetas: dentro de una tarjeta, usar celdas en tono niebla o una lista plana.
- **Don't** usar pastillas para cosas que no son estado (categorías, carnadas, tipos de marea, licencias de datos).
- **Don't** escribir etiquetas en mayúsculas ni con espaciado ancho.
- **Don't** usar íconos dentro de círculos de color, glifos o emojis como íconos; los íconos son SVG de trazo.
- **Don't** agregar sombras a tarjetas o botones.
- **Don't** introducir un segundo color de acento ni usar ámbar, verde o rojo como decoración.
