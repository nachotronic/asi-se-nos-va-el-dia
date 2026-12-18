# Así se nos va el día

Pieza interactiva de periodismo de datos sobre cómo reparten su día los residentes en España, a partir de los microdatos de la **Encuesta de Empleo del Tiempo (EET) 2024-2025 del INE**, con comparación con la edición 2009-2010.

Inspirada en «A Day in the Life of Americans» (Nathan Yau, FlowingData, 2015).

## Ver la pieza
Es una página estática: abre `index.html` con un servidor local (`python3 -m http.server`) o activa GitHub Pages en la rama `main`.

## Ficheros
- `index.html`: la pieza completa (HTML, CSS y JS sin dependencias).
- `data.json`: muestras de 1.000 diarios por tipo de día, ponderadas por FACTORF, y medias por grupo.
- `shares.json`: porcentaje por actividad en franjas de 20 minutos, por sexo, edad y comunidad.
- `ccaa_geo.json`: contornos simplificados de las comunidades autónomas.
- `hist.json`: comparación 2009-2010 frente a 2024-2025.
- `scripts/`: scripts de procesado en Python. Esperan los microdatos descomprimidos del INE (https://www.ine.es/ftp/microdatos/emptiem/); las rutas están escritas a mano al principio de cada script.

## Fuente
INE, Encuesta de Empleo del Tiempo 2024-2025 y 2009-2010, microdatos.

## Reportajes
Cada uno vive en su carpeta, con su página y los scripts de análisis en `scripts/`:
- `agobio/`: Las que nunca llegan a todo
- `teletrabajo/`: La hora que nos devolvió el teletrabajo
- `soledad/`: Solos, una hora y media más al día
- `jovenes/`: Del bar al gimnasio
- `ingresos/`: Las mismas 24 horas, dos días distintos
