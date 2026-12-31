# REPORTE

## Orden 1 — Plano técnico (TUTU / Claude) — 2026-12-30 — ENTREGADO

Archivos en `plano/`:

| Archivo | Contenido |
|---|---|
| `planta-baja.svg` / `.png` | Casa, 2 locales, pasillo, patio, deptos 1 y 2 |
| `planta-alta.svg` / `.png` | Recámaras de la casa, deptos 3 y 4, escalera y galería |
| `generar_plano.py` | Genera los SVG y verifica las medidas |

El SVG está a escala 1:50 en hoja A2 vertical (420 × 594 mm). Imprimir al 100 %, sin "ajustar a página".

### Las medidas suman 10 × 20

- **Frente:** 0.15 + 2.80 local 1 + 0.15 + 2.80 local 2 + 0.15 + 2.45 casa + 0.15 + 1.20 pasillo + 0.15 = **10.00**
- **Frente de deptos:** 0.15 + 1.70 + 0.15 + 2.925 + 0.15 + 2.925 + 0.15 + 1.70 + 0.15 = **10.00**
- **Fondo:** 8.50 casa y locales + 3.50 patio + 6.60 deptos + 1.40 patios de servicio (con barda) = **20.00**

El script comprobó en ambas plantas que muros y espacios cubren el terreno sin huecos ni traslapes, que se llega a cada local, a la casa y a cada depto sin cruzar otra unidad, y que toda sala, cocina, recámara y baño tiene ventana.

### Ajustes y decisiones

1. **Casa en 2 pisos.** En uno solo no cabía junto a los locales. Abajo: vestíbulo, sala-comedor, cocina y medio baño. Arriba: 3 recámaras, baño y lavado. La orden no decía cuántas recámaras; propuse 3.
2. **Patios de servicio de 1.25 m al fondo (agregados).** Con solo el patio central, cocinas y recámaras de los deptos quedaban sin ventana.
3. **Deptos compactos:** 28.44 m² útiles cada uno, los cuatro con la misma distribución (derecho espejo del izquierdo).
4. **Escalera a deptos 3 y 4 en el patio central**, pegada a la casa, con puente y galería. Cubre parte del patio.
5. **Pasillo de 1.20 m libres** entre muros, a cielo abierto, con puerta propia a la calle.

### Por revisar con un arquitecto o DRO local

- Es anteproyecto: no incluye estructura, instalaciones ni trámite.
- Reglamento local: superficie mínima de vivienda, tamaño de patios, estacionamiento, salida de emergencia y baño en los locales (no lo tienen).
- El muro entre recámaras 1 y 2 de la casa no cae sobre el de los locales: necesita trabe.

### Para GEMINI (sin cambiar medidas)

Fachada, de izquierda a derecha vista desde la calle, en metros desde la esquina izquierda:

| Elemento | De – a |
|---|---|
| Local 1: puerta / vitrina | 0.40–1.35 / 1.55–2.75 |
| Local 2: puerta / vitrina | 3.35–4.30 / 4.50–5.70 |
| Casa: puerta | 6.25–7.25 |
| Pasillo: puerta a deptos | 8.65–9.85 |
| Planta alta: ventana recámara 1 / recámara 2 | 0.90–2.90 / 4.60–6.60 |

- El volumen de 2 pisos ocupa de 0 a 8.65; sobre el pasillo (8.65 a 10.00) no hay construcción.
- Alturas propuestas: 2.80 m de piso a piso, 5.60 m a la azotea, más pretil de 0.90 m = 6.50 m.
- Vista aérea, desde la calle: casa 0–8.50, patio 8.50–12.00, deptos 12.00–18.60, patios de servicio 18.60–20.00.

## Orden 1 — Vistas (GEMINI, corrido por Tutu con `agy`) — 2026-12-30 — ENTREGADO

| Archivo en `vistas/` | Contenido |
|---|---|
| `fachada.jpg` | Fachada a la calle, frontal (1344 × 756) |
| `aerea.jpg` | Vista aérea del conjunto (1152 × 864) |
| `guia-fachada.png`, `guia-aerea.png` | Guías geométricas a escala, con las medidas del plano |
| `guias.mjs` | Genera las guías |

**Cómo se hizo:** Tutu sacó del plano dos guías a escala y Gemini (Helium High, en segundo plano, con salida a archivo) les puso materiales y luz.

**Revisión contra el plano:** se encimaron las líneas de la guía sobre cada imagen y se compararon a la vista.

- Fachada: coinciden los 10.00 m de frente, las 3 puertas, las 2 vitrinas, las 2 ventanas de planta alta, el portón de 1.20 m y la altura de 6.50 m. Se rechazaron 3 versiones: encogían el edificio del fondo o techaban el pasillo.
- Aérea: coinciden los dos edificios, patio, escalera, puente, galería, pasillo, bardas, patio de servicio y todos los huecos visibles.
- Diferencias menores: unos centímetros en marcos y remate de la barda. El follaje del árbol es decorativo. **Para construir mandan las cotas del plano, no los renders.**

El plano no fijaba las alturas de puertas (2.10), portón (2.40), bardas (2.60) ni ventanas; son propuesta. Los materiales también.

**Peticiones a Gemini:** 5 imágenes generadas (4 de fachada, 1 aérea).

## Estado de la Orden 1: COMPLETA

Plano técnico, fachada y vista aérea entregados en el repo. No queda nada pendiente de esta orden.

---

# Orden 2 — Terreno 8.00 × 20.00 — 2026-12-31 — ENTREGADO

2 locales, 5 departamentos y 1 cajón de 5.50 × 2.70 m. Planos, fachada, vista aérea y tabla de cumplimiento en [`orden-2-8x20/REPORTE.md`](orden-2-8x20/REPORTE.md).

**Ojo:** los espacios cumplen sus mínimos, pero el Art. 159 pide de 6 a 7 cajones y solo cabe 1. Hay que consultarlo con Desarrollo Urbano antes de tramitar.

---

# Orden 3 — Tres terrenos en esquina, 24.00 × 20.00 — 2026-12-31 — ENTREGADO

4 locales (3 al frente de 7.80, 7.80 y 7.75 m, y 1 lateral de 3.20 m), 10 departamentos y 10 cajones. Los accesos no quitan nada de los 24 m del frente. Planos, vistas y tabla en [`orden-3-esquina-24x20/REPORTE.md`](orden-3-esquina-24x20/REPORTE.md).

**Ojo:** los 10 deptos van en planta alta, porque la planta baja de atrás la ocupan los cajones. Faltan 6 cajones que el Art. 159 pide por los locales y empleados. Zonificación y ochavo de la esquina hay que consultarlos antes de tramitar.
