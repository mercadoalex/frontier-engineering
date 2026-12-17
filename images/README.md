# Imágenes de la presentación

Las 13 imágenes actuales son ilustraciones vectoriales originales (SVG), generadas con `tools/make_images.py`; no incluyen logos ni capturas de terceros. `qr.svg` apunta a la presentación publicada (https://mercadoalex.github.io/frontier-engineering/). Para reemplazar una, copia tu propio archivo (jpg, png o webp) con el mismo nombre y **borra el `.svg`**: se busca primero jpg, luego png, webp, svg y jpeg, así que un jpg o png ya tiene prioridad sobre el svg.

Coloca aquí los archivos con estos nombres (jpg, png, webp o svg). Aparecen solos, sin editar el HTML.
Proporción recomendada 16:9 (por ejemplo 1280×720). Usa solo imágenes propias, con licencia o con permiso de uso (logos, capturas de terceros, etc.).

| Archivo | Diapositiva | Sugerencia |
|---|---|---|
| `portada` | Portada | Imagen de portada |
| `pilotos` | Los pilotos de IA no llegan a producción | Gráfico del "valle" entre piloto y producción |
| `frontera` | ¿Qué es "la frontera"? | Diagrama modelo / organización |
| `palantir` | Origen: Palantir, Devs y Deltas | Logo o imagen de Palantir |
| `fde` | Qué hace un FDE | Ingeniero con un cliente |
| `evolucion` | Cómo evolucionó el desarrollo backend y frontend | Línea de tiempo de arquitecturas |
| `replit` | Replit y SaaStr | Captura del tuit de Lemkin o logo |
| `moltbook` | Moltbook | Captura del reporte de Wiz o logo |
| `clinejection` | Clinejection | Diagrama de la cadena de ataque |
| `incidentes` | Respuesta a incidentes | Dashboard de observabilidad |
| `kiro` | Kiro: construyes el sistema... | Captura de Kiro o de archivos steering |
| `ejercicio` | Mapeemos un proceso | Pizarrón o diagrama de proceso |
| `qr` | Gracias | Código QR de contacto |

En la presentación, la tecla **P** oculta los recuadros vacíos.

## Regenerar
- Ilustraciones: `python3 tools/make_images.py`.
- QR (necesita Node): `npm i qrcode` en una carpeta temporal y `QRCode.toString(url,{type:'svg',margin:2,errorCorrectionLevel:'M'})`, guardando el resultado en `images/qr.svg`.
