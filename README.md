# Frontier engineering. ¿Ingeniería de frontera?

Presentación web (HTML, CSS y JS sin dependencias ni build). Unos 60 minutos, 48 diapositivas con notas del orador.

## Uso
Abrir `index.html` o servir la carpeta (`python3 -m http.server`).

| Tecla | Acción |
|---|---|
| → / Espacio | Siguiente (revela elementos paso a paso) |
| ← | Anterior |
| N | Notas del orador |
| T | Cronómetro |
| O | Índice de diapositivas |
| F | Pantalla completa |
| S | Abre la **vista del presentador** (ventana aparte) |
| P | Oculta los recuadros de imagen vacíos |

Se puede enlazar una diapositiva con `#número`, por ejemplo `index.html#17`.

## Publicar en GitHub Pages
Settings → Pages → Source: *Deploy from a branch* → rama `main`, carpeta `/ (root)`.

## Contenido
El contenido en español está en `index.html`; las fuentes están en la última diapositiva. Algunas cifras vienen de fuentes secundarias: verifícalas antes de citarlas.

## Imágenes
Ver `images/README.md`: lista de nombres de archivo esperados.

## Guion y vista del presentador
- Cada diapositiva tiene un guion completo (qué decir, tips, preguntas y transiciones) dentro de `index.html` (`<aside class="notes">`).
- **S** abre `presenter.html`: diapositiva actual y siguiente, guion, cronómetro contra el tiempo planeado y botones para avanzar. Las dos ventanas se sincronizan (misma pestaña del navegador, mismo origen). Mueve la ventana del presentador a tu pantalla y la principal al proyector.
- El texto del guion atenuado se "despliega" al revelar cada elemento de la diapositiva.
- **N** muestra el guion sobre la propia presentación (para ensayar con una sola pantalla).
- `GUION.md` es el guion en texto, para imprimir. Se regenera con `python3 tools/export_guion.py`.
