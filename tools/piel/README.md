# Con qué se hizo la "piel" de los juegos

Scripts que generan los dibujos, voces, música y efectos de Cajitas, Palabra secreta y Rosco viajero (carpeta `piel/` de cada juego).
Son para la próxima vez que haya que cambiar algo: el juego no los usa para funcionar.

- `arte/`: escenas y personajes en Blender (`bpy`), con modelos de Quaternius (CC0).
- `audio/`: efectos (`sfx.py`) y música (`musica2.py`).
- `voz/`: frases del narrador (`lineas_<juego>.js`) y grabación con Kokoro (`gen.py <juego>`).
- `hojas.py`, `emofont.py`, `voces.py`: juntan los cuadros en hojas, arman la tipografía de emojis 3D y empaquetan las voces.
- `arma_<juego>.py`: copia todo a `piel/`. `cierre.py <juego>`: ícono, créditos y `sw.js` (hay que correrlo después de cualquier cambio, para que los celulares se actualicen).

Las rutas apuntan a `/home/claude/...`, el lugar donde se trabajó; hay que ajustarlas si se usan en otra computadora.
