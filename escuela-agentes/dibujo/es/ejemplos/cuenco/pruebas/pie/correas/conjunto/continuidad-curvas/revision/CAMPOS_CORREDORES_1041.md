# Tanda 1041 · Seis campos en corredores nuevos

Se ajustan por separado A2, B1, B2, C3, D2 y D5, fuera de los seis soportes ya renderizados. Se prueban columnas/filas alternas no usadas para el ajuste y se miden tres escalas después del redondeo. La tabla compara con 992 en la validación impar a σ1.15.

| ID | Error objetivo 992 → campo | Control |
|---|---:|---|
| A2 (corrección) | 12.80 → 6.97 | Empalme longitudinal 6.49 → 4.20. |
| B1 (corrección) | 2.78 → 1.68 | El vecino mejora; el empalme normal sube 3.21 → 3.26. |
| B2 (corrección) | 4.34 → 2.13 | Entrada alta intacta; se ajusta la caída interior. |
| C3 (corrección) | 21.96 → 14.09 | Vecino 9.98 → 7.45; píxeles x≥1254 intactos. |
| D2 (corrección) | 9.91 → 7.70 | Exterior sin editar; el empalme longitudinal mejora. |
| D5 (corrección) | 3.56 → 2.79 | Sombra sin editar; el centro que 1040 mejoró no es parte de este campo. |

El CSV principal usa 992 como ancla. El CSV de transferencia invierte los dos argumentos de estudio para comprobar si también se puede añadir cada campo a la evidencia local de 1040, **sin adoptar toda la 1040**. Ambos escenarios mejoran 36/36 comprobaciones objetivo; en los demás controles el mayor deterioro es 0.21 unidades RMS. Esto permite integrarlos y evaluar los matices visualmente; no es una aceptación.

**Estado:** seis de diez campos preparados. Quedan A1, A4, C4 y D3. No se ha renderizado otra lámina ni cambiado la 992; archivo 33/100.
