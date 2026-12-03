# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

(App web estática instalable como PWA y empaquetada como APK de Android con Capacitor en `movil/`. El lenguaje visual es el de la web, no el nativo de Android.)

## Users

Pescadores recreativos de Chile, de aficionados de fin de semana a pescadores frecuentes, que pescan desde la orilla, el roquerío o en agua dulce, de Arica a Magallanes.

- **Antes de salir:** revisan el pronóstico, las mareas, la luna y la actividad de peces del lugar para decidir si vale la pena ir y a qué hora.
- **En el lugar:** muchas veces sin señal, confirman vedas, tallas mínimas y cuotas de la especie que sacaron, y miran la marea.
- **Después:** registran sus capturas en la bitácora, ordenadas por carpetas, y llevan consigo su licencia de pesca.

## Product Purpose

Juntar en una sola app gratuita todo lo que un pescador recreativo en Chile necesita para salir a pescar y hacerlo dentro de la ley: mareas, pronóstico, normas de Sernapesca, bitácora de capturas y licencia. Le va bien al producto cuando el pescador abre jPique en vez de juntar la información de varias páginas, y cuando confía en que lo que dice sobre vedas y tallas está al día.

## Positioning

- **Normas chilenas al día:** vedas, tallas, cuotas y temporadas de Sernapesca 2026-2027 por especie y región, con la norma citada en cada ficha.
- **Funciona completa sin señal:** el pronóstico se guarda dentro de la app cada día y las mareas se calculan con mareógrafos del UHSLC hasta fines de 2028.
- **Gratis y sin cuentas:** no hay registro. Las capturas, las carpetas y la licencia se guardan solo en el teléfono y nunca se envían a un servidor.
- **Todo en un solo lugar:** mareas, pronóstico, normas, bitácora, licencia y tips en la misma app.

## Operating Context

- Se usa al aire libre, en la orilla o el roquerío, con sol fuerte y a veces con las manos mojadas o sucias.
- A menudo sin señal o con señal débil. Lo esencial tiene que funcionar offline.
- Pestañas actuales: Hoy, Mareas, Especies, Capturas, Tips y Normas. También hay una ruleta «¿salgo a pescar?» como juego.
- La app se actualiza sola desde GitHub Pages. Todos los días a las 06:15 de Chile se vuelve a armar con el pronóstico del día.

## Capabilities and Constraints

- 81 lugares de pesca de Arica a Magallanes, con coordenadas aproximadas (±2 km) en `app/src/lugares.py`.
- Datos: viento y temperatura de MET Norway (CC BY 4.0, con crédito visible), olas de NOAA WaveWatch III vía PacIOOS, mareas calculadas por la app, y sol, luna y actividad de peces calculados con fórmulas astronómicas públicas.
- Aysén y Magallanes (salvo Puerto Williams) no tienen predicción de mareas. Las mareas no sirven para navegar: son alturas sobre el nivel medio del mar, no sobre el nivel de reducción del SHOA.
- Stack: un solo archivo `app/src/index.template.html` (HTML, CSS y JS sin framework) que arma `app/src/construir.py`, más un service worker. Las librerías (pdf.js, JSZip) van incluidas en `app/lib/`; la tipografía es la del sistema del teléfono.
- Según el README, mantener la app cuesta $0: todas las fuentes permiten uso comercial gratis, también con publicidad.
- El APK nativo pide Android 7 o superior.
- Las vedas, tallas y cuotas se revisan a mano una vez al mes contra la planilla de Sernapesca.

## Brand Commitments

- Nombre: **jPique**. Idioma: español de Chile (`es-CL`).
- Hay que mantener un espacio para un auspiciador, la «Tienda recomendada» (hoy El Señuelo), que se configura en `app/anuncio.json`.

## Evidence on Hand

- Fotos de especies en `app/fotos/`, con su licencia registrada en `FUENTES_Y_LICENCIAS.md`. Algunas fichas todavía no tienen foto con licencia comercial y necesitan foto propia.
- Fuentes y licencias de cada dato en `FUENTES_Y_LICENCIAS.md`.
- No hay testimonios, cifras de uso ni reseñas: no hay que inventarlos.

## Product Principles

1. **Lo legal primero y bien citado:** una veda o una talla mínima equivocada le puede costar una multa al pescador. Cada norma muestra su fuente y su fecha.
2. **Sin señal, sigue funcionando:** nada esencial puede depender de internet en el momento de usarlo.
3. **Los datos del pescador son del pescador:** sin cuentas, sin servidores, y con copia de seguridad que el propio pescador controla.
4. **Una sola parada:** si el pescador necesita algo para salir a pescar, tiene que estar en jPique y no en otra página.

## Accessibility & Inclusion

- Tiene que leerse bien a pleno sol en la orilla, lo que exige buen contraste y texto de tamaño suficiente.
- La app ya limita el tamaño de letra del teléfono a 115 % en el APK para que no se desarmen las columnas. Esto queda como una restricción técnica actual, no como una meta.
