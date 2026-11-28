# 🧭 ¿Dónde lo dejé?: plugin para Fenn

Al volver al PC te recuerda qué estabas haciendo y lo deja todo como estaba con un clic.

*[Read in English](README.md)*

La interfaz está en español e inglés: sigue el idioma de Windows y se cambia con los botones
**English / Español** al pie de la página del plugin.

Plugin para la notch de [Fenn](https://fenn.click) (Windows). Id del plugin: `vd-retorno`.

## Qué hace

Cuando te levantas del ordenador (sin tocar teclado ni ratón durante 5 minutos, configurable),
el plugin guarda una foto de lo que estabas haciendo:

- la **ventana activa** y su título (el documento, la pestaña, el vídeo…),
- las **ventanas abiertas** en el orden en que estaban,
- los **archivos que usaste** en las horas anteriores (de *Recientes* de Windows).

Al volver, **la notch se abre sola** con una tarjeta tipo «Has vuelto tras 23 min. Estabas en Word —
informe.docx», y un botón **«Volver a dejarlo todo como estaba»** que:

- trae cada ventana al frente en su orden original (la que usabas queda arriba),
- vuelve a abrir las apps que se cerraron mientras tanto,
- deja a un clic los archivos recientes.

También verás tus pausas recientes (a qué hora te fuiste y cuánto tiempo).

## Detalles

- Ausencia a partir de 2, 5, 10 o 15 minutos.
- «Abrir al volver» se puede desactivar. Entonces solo verás un aviso en el tile.
- Si hay un vídeo o un juego a **pantalla completa** delante, no cuenta como ausencia.

## Requisitos

- Windows 10 u 11 con [Fenn](https://fenn.click) 0.6 o posterior.
- [Python 3.8+](https://www.python.org/downloads/windows/) disponible como `python` en el PATH.
- Nada más: solo usa la biblioteca estándar de Python.

## Instalación

**Desde Fenn (recomendado)**

1. En Fenn, abre la sección de **Plugins** y elige instalar desde un enlace de GitHub.
2. Pega la dirección de este repositorio: `https://github.com/adrielmajo/fenn-donde-lo-deje`.
3. Acepta el aviso: los plugins se ejecutan con tus permisos, como cualquier programa.

**A mano**

1. Descarga el ZIP de la última versión (**Releases**) o pulsa **Code → Download ZIP**.
2. Copia la carpeta en `%APPDATA%\Fenn\plugins\vd-retorno` (el nombre de la carpeta tiene que ser `vd-retorno`).
3. Fenn la detecta sola en unos segundos. Si no, reinícialo.

Para desinstalar, borra `%APPDATA%\Fenn\plugins\vd-retorno` y sus datos en `%APPDATA%\Fenn\plugin-data\vd-retorno`.

## Archivos

| Archivo | Para qué |
|---|---|
| `LICENSE` | GNU GPL v3.0 |
| `README.es.md` | Este documento |
| `README.md` | Este documento en inglés |
| `THIRD-PARTY-NOTICES.txt` | Licencia MIT del SDK `fenn.py` |
| `fenn.py` | SDK de plugins de Fenn para Python (MIT) |
| `i18n.py` | Textos de la interfaz en inglés y español |
| `main.py` | El plugin (lógica y vistas de la notch) |
| `plugin.toml` | Manifiesto que lee Fenn (nombre, icono, comando, tamaño) |
| `win.py` | Utilidades de Windows con ctypes (ventanas, inactividad, portapapeles, papelera) |

## Privacidad

Todo se queda en tu PC (`%APPDATA%\Fenn\plugin-data\vd-retorno`). No hay conexiones de red.

## Licencia

Código bajo **GNU GPL v3.0** (ver [LICENSE](LICENSE)). El archivo `fenn.py` es el SDK de plugins de Fenn,
distribuido bajo licencia MIT (ver [THIRD-PARTY-NOTICES.txt](THIRD-PARTY-NOTICES.txt)).

Plugin no oficial: no está afiliado a Fenn ni a sus autores.
