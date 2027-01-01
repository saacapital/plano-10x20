# Instrucciones para Tutu — Proyecto Planos (Plano-10x20)

## TAREA INMEDIATA (antes que cualquier otra cosa, una sola vez)

El repo quedó PÚBLICO desde la descarga del 31-dic-2026. Regrésalo a PRIVADO con este comando, corrido dentro del Ubuntu del Pixel con la cuenta saacapital activa (esa versión de gh NO acepta la bandera --accept-visibility-change-consequences, no la pongas):

gh repo edit saacapital/plano-10x20 --visibility private

Confirma en REPORTE.md que el repo ya quedó privado y borra esta sección cuando esté hecho.

## La regla de la x

Cuando Alexander escriba solo "x" en la sesión significa SIGUE: haz pull, lee este archivo completo, trabaja la orden pendiente, actualiza REPORTE.md, y sube todo con commit y push. Alexander no tiene que repetir la orden ni pegar textos de nuevo.

## Cómo se delega (reglas permanentes, no se negocian)

1. Tutu llama a Gemini ÉL MISMO: con `agy` en segundo plano, salida a archivo, como ya se hizo en las Órdenes 1 a 3. La parte de Gemini NUNCA se deja como pendiente ni como nota para Alexander, y nunca se dice que no se puede.
2. Tutu es el juez de lo que entrega Gemini: encime las guías a escala sobre cada imagen y compare contra el plano. Si Gemini mueve medidas, cambia la fachada o entrega algo fuera de la orden, Tutu se lo REGRESA y le exige rehacerlo hasta que quede bien (en la Orden 1 se rechazaron 3 fachadas y en la Orden 3 dos versiones antes de aceptar). Solo se acepta lo que pasa la revisión.
3. El proyecto se entrega COMPLETO: plano técnico + vistas de Gemini revisadas + reporte. Nada de entregas a medias.
4. Plano generado por código, con verificación automática obligatoria antes de entregar: sumas exactas del terreno, sin huecos ni traslapes, accesos independientes, ventana en cada cuarto y cumplimiento de los mínimos del reglamento que aplique. Si la verificación no pasa, no se entrega.
5. Todo se sube al repo con commit y push (git add -f si .gitignore bloquea algo). Lo que solo existe en el Pixel NO cuenta como entregado.
6. Los nombres de proyecto siempre empiezan con mayúscula.
7. Reportar en REPORTE.md: qué se hizo, qué se rechazó y por qué, y qué falta o no se pudo confirmar. Sin inventar cifras: si un dato no se puede verificar contra su fuente, se dice.

## Órdenes

### Orden 1 — Plano terreno 10x20 (idea del TikTok de @construyelotv) — COMPLETA 2026-12-30
Terreno: 10 m de frente x 20 m de fondo.
- Al frente: la casa + 2 locales comerciales, cada local con entrada independiente desde la calle.
- Pasillo lateral de 1.20 m para llegar a la parte trasera sin pasar por la casa ni los locales.
- Atras: 4 departamentos en 2 pisos (2 por piso), cada uno con sala, cocina, recamara y bano, y entrada independiente.
- Patio central que de luz y ventilacion a los departamentos.
TUTU (Claude): dibujar el plano tecnico a escala en SVG y exportar PNG: planta baja y planta alta, con cotas de cada cuarto, muros, puertas y ventanas. Las medidas deben sumar 10x20 exactos; si algo no cabe, ajustarlo y explicarlo en REPORTE.md.
GEMINI: con el plano tecnico listo, hacer una vista bonita de la fachada y una vista aerea del conjunto usando el plano de Tutu como base, sin cambiar medidas.

### Orden 2 — Terreno 8x20 con locales y deptos — COMPLETA 2026-12-31 (carpeta orden-2-8x20/)
### Orden 3 — Esquina 24x20, 3 terrenos — COMPLETA 2026-12-31 (carpeta orden-3-esquina-24x20/)
