# jPique

App gratuita para pesca recreativa en todo Chile, de Arica a Magallanes: mareas, vedas, tallas, cuotas, actividad de peces, luna, bitácora de capturas con carpetas y licencia de pesca. App nativa para Android (APK) y también instalable desde el navegador; funciona sin señal.

## Cómo se actualiza

1. Haces un cambio (en `app/src/index.template.html`, `app/anuncio.json`, las fotos, etc.).
2. Lo subes a GitHub (`git add .`, `git commit -m "qué cambiaste"`, `git push`).
3. GitHub revisa que el código no tenga errores y publica la app sola en unos 2 minutos (pestaña **Actions**). Si la revisión falla, no se publica nada y la versión anterior sigue funcionando.
4. Quien tenga la app abierta ve el aviso **«Hay una versión nueva de la app → Actualizar»**. También pueden ir a **Normas → Versión de la app → Buscar actualización**. Sus capturas, carpetas y licencia no se borran.

Además, todos los días a las 06:15 GitHub vuelve a armar la app con el pronóstico del día, para que funcione sin señal con datos frescos. Eso no muestra el aviso de versión nueva.

> GitHub pausa las tareas diarias si el repositorio pasa 60 días sin cambios. La publicación diaria se vuelve a activar sola cada día para que eso no pase. Si aun así se pausa: pestaña **Actions → Publicar app → Enable workflow**.

## App para Android (APK nativo)

La carpeta `movil/` convierte la app en una app nativa de Android con [Capacitor](https://capacitorjs.com/): los archivos van dentro del APK, funciona completa sin señal y no depende de Chrome.

- **Descargar:** https://github.com/Chxxtxs/jpique/releases/download/apk/jpique.apk
- **Se actualiza sola:** el botón «Actualizar» baja de GitHub Pages solo los archivos que cambiaron (según `archivos.json`) y recarga, sin reinstalar. Si la versión nueva falla al abrir, la app vuelve a la anterior.
- **Cuándo hace falta un APK nuevo:** solo si cambias algo de `movil/` (permisos, plugins, íconos). Sube el número en `movil/nivel-nativo.txt`: la app pedirá instalar el APK nuevo en vez de actualizarse sola. GitHub lo compila (pestaña **Actions → Crear APK**) con la firma guardada como secreto.

Probar el proyecto Android en el computador (necesita Node.js; para compilar, Android Studio):

```
python app/src/construir.py --offline
cd movil
npm install
npm run sync
```

## Cambiar la tienda recomendada

Edita `app/anuncio.json`. Con `"activo": false` el aviso desaparece. El logo va en `app/` con un nombre que empiece con `anuncio-`.

## Probar en el computador

```
python app/src/construir.py --offline
python app/src/servidor.py 5179
```

Luego abre http://localhost:5179 (o, desde el celular en la misma red Wi-Fi, la dirección que imprime el servidor).

## Mantenimiento

| Qué | Cuándo | Cómo |
|---|---|---|
| Vedas, tallas y cuotas | Cuando llegue un aviso | GitHub revisa todos los días la página de Sernapesca y abre un aviso en **Issues** si hay una planilla nueva. Compárala con `ESPECIES` en `app/src/index.template.html`, pon el nombre del archivo nuevo en `app/src/planilla_revisada.txt` y cierra el aviso |
| Tabla de mareas | Antes de 2029 | `pip install utide numpy` y `python app/src/mareas_chile.py` |
| Lugares de pesca | Cuando quieras agregar uno | Editar `app/src/lugares.py` (nombre, región, tipo y coordenadas); el resto se asigna solo |
| Registro de fuentes | Si cambian las fotos | `python app/src/registro_fuentes.py` |

## Costo

$0. Todas las fuentes permiten uso comercial gratis (también con publicidad). Detalle en [FUENTES_Y_LICENCIAS.md](FUENTES_Y_LICENCIAS.md).
