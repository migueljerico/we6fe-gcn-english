# ⚽ Winning Eleven 6 Final Evolution — English Translation

![GameCube](https://img.shields.io/badge/GameCube-GW6JEM-6E4CFF?style=for-the-badge&logo=nintendo&logoColor=white)
![Idioma](https://img.shields.io/badge/Idioma-Ingl%C3%A9s-1F6FEB?style=for-the-badge&logo=googletranslate&logoColor=white)
![Versión](https://img.shields.io/badge/Versi%C3%B3n-1.0-blue?style=for-the-badge&logo=git&logoColor=white)
![Formato](https://img.shields.io/badge/Parche-PPF%203.0-orange?style=for-the-badge&logo=databricks&logoColor=white)
![Estado](https://img.shields.io/badge/Estado-Publicada-brightgreen?style=for-the-badge&logo=checkmarx&logoColor=white)
![Licencia](https://img.shields.io/badge/Licencia-MIT-yellow?style=for-the-badge&logo=open-source-initiative&logoColor=white)

![ISO](https://img.shields.io/badge/ISO%20final-c074dc13-8957e5?style=for-the-badge&logo=archive&logoColor=white)
![PPF](https://img.shields.io/badge/PPF-33.831%20entradas-2ea043?style=for-the-badge&logo=gitdiff&logoColor=white)
![Verificado](https://img.shields.io/badge/PPF%20check-MATCH-brightgreen?style=for-the-badge&logo=checkmarx&logoColor=white)
![IA](https://img.shields.io/badge/IA-DeepSeek%20V4.1%20Flash-412991?style=for-the-badge&logo=openai&logoColor=white)

*Traducción completa al inglés de **World Soccer Winning Eleven 6 Final Evolution** (Nintendo GameCube).*
*Parche PPF acumulativo, verificado byte a byte contra la ISO japonesa original.*

> 🎮 **Juego:** World Soccer Winning Eleven 6 Final Evolution (`GW6JEM`)
> 📦 **Formato:** PPF 3.0 sobre ISO japonesa limpia
> ✅ **Estado:** **v1.0 publicada**
>
> 📰 **Publicado en:** [ROMhacking.net](https://www.romhacking.net/translations/8247/) · [RetroGameTalk](https://retrogametalk.com/threads/gamecube-world-soccer-winning-eleven-6-final-evolution-english-1-0.78265/)

---

## 📑 Índice

1. [Descripción](#-descripción)
2. [Características](#-características)
3. [Cómo se hizo](#-cómo-se-hizo)
4. [Capturas](#-capturas)
5. [Texturas modificadas](#-texturas-modificadas)
6. [Cómo aplicar el parche](#-cómo-aplicar-el-parche)
7. [Verificación](#-verificación)
8. [Limitaciones conocidas](#-limitaciones-conocidas)
9. [Créditos](#-créditos)
10. [Asistencia de IA](#-asistencia-de-ia)
11. [Changelog y licencia](#-changelog-y-licencia)

---

## 📖 Descripción

Este proyecto continúa la **base inglesa 0.3 de ADONF** para la versión de
GameCube y la lleva hasta una traducción completa, usando la **versión de PS2 de
Pino** como referencia para nombres de clubes, jugadores y plantillas.

El resultado es un **parche PPF acumulativo** que se aplica sobre una ISO
japonesa limpia y deja el juego íntegramente en inglés, incluyendo textos,
nombres, comentarios, pantallas de arranque y errores del ejecutable.

> 🎮 **Un hobby personal.** Me gustan los juegos retro y disfruto aplicando IA y
> Python a algo que conozco desde siempre. Este es el primer proyecto de una
> línea de **traducciones de videojuegos** que iré publicando, combinando
> ingeniería inversa, automatización y modelos de lenguaje.

---

## ✨ Características

| Área | Estado |
| :--- | :--- |
| Menús, modos, opciones, ayudas y confirmaciones | ✅ Traducidos |
| Liga, copa, Master League, temporada, traspasos y contratos | ✅ Traducidos |
| Selección de equipo, formación, tácticas, HUD, resultados y repeticiones | ✅ Traducidos |
| Nombres de jugadores (2.197), clubes, selecciones y kit names | ✅ Traducidos |
| COMM NAME (3.927 entradas) + mapa jugador→entrada | ✅ Traducido |
| Editor de NAME (Shift-JIS de ancho completo) | ✅ Corregido y verificado |
| Bug original de Konami: color titular/suplente | ✅ Corregido |
| Crédito `2026 TRANSLATED BY @migueljerico` en el título | ✅ Añadido |
| Pantallas de arranque y error del DOL | ✅ Traducidas |

---

## 🔬 Cómo se hizo

El parche no se ha hecho con editores gráficos, sino con **programación en
Python** y análisis binario del juego:

| Técnica | Uso |
| :--- | :--- |
| **Python + NumPy + Pillow** | Lectura/escritura de la ISO, decodificación de texturas CI4/CI8/CMPR, *swizzling* de tiles GX, cuantización de paletas y comparación de imágenes (IoU, error medio, PSNR). |
| **zlib / struct** | Descompresión de los contenedores TEX (AFS/FST), recompresión de los streams modificados y parseo de cabeceras. |
| **AFS / FST** | Parseo de la tabla de entradas (little-endian), extracción de los REL y localización de tablas de texto, nombres y texturas. |
| **Capstone** | Desensamblado PowerPC del `main.dol` y de los 12 REL, con las tablas de relocalización resueltas. |
| **Dolphin savestates** | Descompresión LZ4 en Python puro y lectura de RAM para verificar direcciones, objetos de texto y registros de jugador. |
| **PPF** | Generación y verificación byte a byte del parche contra la ISO japonesa limpia (`check: MATCH`). |
| **Experimentos diferenciales** | Cambios controlados en el juego y *diff* del option file (`.gci`) para localizar campos: altura, edad, pie, OFFENCE, DEFENCE y el mapa del COMM NAME. |

Los **KIT NAME** usan espacios en lugar de guiones: el juego no dibuja en la camiseta los nombres que contienen -.

También se ha trabajado la **codificación de texto**: conversión a Shift-JIS de
ancho completo para el editor de nombres, transliteración katakana→romaji,
mapa jugador→entrada del pool de comentarios (con el desfase −23 de la tabla de
sonidos) y respeto estricto del tamaño alineado de cada hueco.

Todo el código de apoyo (parseo, decodificación, parcheo y verificación) está
en Python y se ha ejecutado contra la ISO real, comprobando en cada paso que el
*diff* quedaba confinado a las zonas previstas.

---

## 📸 Capturas

| Pantalla de título | Crédito |
| :---: | :---: |
| ![Título](docs/title.png) | ![Crédito](docs/credit.png) |

| MODIFY PL. — Italia (stats en inglés) | MODIFY PL. — Corea |
| :---: | :---: |
| ![Italia](docs/modify_italy.png) | ![Corea](docs/modify_korea.png) |

| Editor de nombres (teclado ABC) | Error de lectura del disco |
| :---: | :---: |
| ![Editor](docs/name_editor.png) | ![Error](docs/disc_error.png) |

---

---

## 🎨 Texturas modificadas

Además del texto, buena parte del trabajo fue sobre **texturas horneadas** del
juego (atlas CI4/CI8/CMPR): etiquetas de formación, cabeceras de estadísticas,
hojas de táctica, paneles de edición y pantallas del ejecutable. Se trabajó
siempre desde la textura del ISO actual, conservando paletas, índices y el
*swizzling* de tiles GX.

**Hojas de táctica** (japonés → inglés):

| Antes (JP) | Después (EN) |
| :---: | :---: |
| ![Tácticas JP](docs/textures_tactics_jp.png) | ![Tácticas EN](docs/textures_tactics_en.png) |

**Etiquetas de estadísticas** (arriba japonés, abajo inglés):

![Stats](docs/textures_stats.png)

**Atlas de formación** (etiquetas SUBS LEFT / THROWER / FOREIGN y chapas de posición):

| Antes (JP) | Después (EN) |
| :---: | :---: |
| ![Formación JP](docs/textures_formation_jp.png) | ![Formación EN](docs/textures_formation_en.png) |

**INSERT PL / ALL STARS** (captura en juego, página 2/4: etiquetas y listas):

![ALL STARS 2/4](docs/allstars_2-4.png)


---

## 🛠️ Cómo aplicar el parche

1. Parte de una **ISO japonesa limpia** de *Winning Eleven 6 Final Evolution*
   (GameCube, `GW6JEM`).
   - MD5 de referencia: `db339f4d36b698e0c18de99a91c0c165`
2. Aplica **`WinningEleven6FE_GCN_english_v1.0.ppf`** con
   [ppf-o-matic3](https://www.romhacking.net/utilities/354/) o cualquier
   herramienta PPF 3.0.
3. Comprueba el MD5 de la ISO resultante (ver [Verificación](#-verificación)).
4. Prueba en **Dolphin** o en hardware original.

> ⚠️ No apliques el parche sobre una ISO ya parcheada. Es **acumulativo** e
> incluye la base de ADONF 0.3. Parte siempre del ISO japonés limpio.

---

## ✅ Verificación

| Elemento | Valor |
| :--- | :--- |
| ISO japonesa limpia (MD5) | `db339f4d36b698e0c18de99a91c0c165` |
| **ISO resultante (MD5)** | **`c074dc1306825c1dbdd83c012745fb3e`** |
| **Parche PPF (MD5)** | **`18a5c6f2021636ceb95f34e57cf81e66`** |
| Entradas del PPF | 33.831 |
| Comprobación `check` | **MATCH** (reproduce la ISO byte a byte) |

---

## ⚠️ Limitaciones conocidas

- **Stats avanzadas (23 de 25):** la tabla de habilidades está localizada y
  seis campos son editables (altura, edad, pie, tiro especial, OFFENCE y
  DEFENCE), pero el código que aplica el resto **no se ha localizado**. Queda
  pendiente para una build posterior a 1.0.
- **Team History:** los valores de las tarjetas amarilla/roja quedan 6-8 px
  desplazados respecto a sus iconos. Es un **defecto del diseño original** de
  Konami; corregirlo exige localizar el builder de celdas o tocar la textura.
- **Índice ABC de COMM NAME:** no implementado. La rejilla sigue siendo kana;
  una versión alfabética requiere código nuevo.
- **Fiorentina:** conserva los **alias originales** (Jakob, Monro, Skriabin…)
  porque sus stats, nacionalidad y audio siguen siendo los del alias.

---

## 👏 Créditos

- **ADONF** — autor de la base inglesa 0.3 para GameCube. Este proyecto es una
  continuación de su trabajo.
- **Pino** — versión de referencia de PS2 para nombres y plantillas.
- **JSR**, **Lorenzolamas** y el equipo **EXPERiENCE** — acreditados por ADONF.
- **@migueljerico** — continuación de la traducción, corrección de nombres,
  textos de interfaz e investigación de glifos y texturas.
- **Konami** — juego original.

---

## 🤖 Asistencia de IA

Traducción realizada en varias fases con distintos modelos:

| Fase | Modelo | Aportación |
| :--- | :--- | :--- |
| 1 | GLM Flash 5.3 | Primera pasada de menús e interfaz |
| 2 | Deepseek 4.1 Flash | Menús, entrenamiento, tarjeta de memoria y QA |
| 3 | GPT-6 Luna | Formatos de textura, CMPR/TEX y mapeo de recursos |
| 4 | MiMo-V2.6-Pro | Contenedores AFS, 1.566 texturas TEX y arranque |
| 5 | LongCat 2.5 | Desensamblado PowerPC, tablas de fuentes |
| 6 | **DeepSeek V4.1 Flash 1017** | COMM NAME, transliteración, nombres reales, rejilla, alineación de texturas, tablas de clubes y créditos |

---

## 📄 Changelog y licencia

- Historial completo: **[CHANGELOG.md](CHANGELOG.md)**
- Licencia: **MIT** (ver [LICENSE](LICENSE)). El juego original y sus recursos
  pertenecen a **Konami**; este repositorio solo distribuye el parche de
  traducción.
