# Cajitas 📦👑

Juego familiar de empujar cajas (estilo Shove-it / Sokoban). Sitio estático, sin dependencias: el juego está en `index.html` y los dibujos, música y sonidos en `piel/`.

- 42 niveles (1 a 5 cajas), todos verificados con un solucionador (`tools/`).
- Deshacer según dificultad: Fácil 3, Normal 2, Difícil 1. Ayuda ilimitada.
- **¿Quién juega?**: cada uno tiene su dibujito, su nivel y sus estrellas (el primer jugador que se crea se queda con el progreso que ya había).
- Personajes y mundos en 3D según la cantidad de cajas: la granja, el bosque, el depósito, la nieve y el castillo. En modo princesa son regalitos.
- Modo princesa, efectos, 4 músicas y 5 ambientes grabados. Guarda preferencias y progreso.
- En la tele se juega con los números del control: 2 arriba, 4 izquierda, 6 derecha, 8 abajo, 3 deshace, 5 ayuda, 1 reinicia y 0 menú. En los menús, cada botón muestra su número.
- Bilingüe: ES · EN · Los dos (`pf-lang.js`).
- Controles: flechas/WASD, deslizar, tocar un lugar, flechas en pantalla, control de la tele (OK = menú) o joystick.
- Con `?hub=CODE` muestra el botón para volver a PF Juegos.

## Regenerar niveles
```
node tools/gen.js <semilla> '<config json>' > levels.json
node tools/verify.js
```

## Dibujos y sonidos
Créditos en `piel/CREDITOS.md`. Los scripts que los generan están en `tools/piel/`. Si cambia algo de `piel/`, hay que correr `tools/piel/cierre.py cajitas` para que los celulares bajen la versión nueva.
