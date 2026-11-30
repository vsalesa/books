# Centro de campaña · «Cuanto mejor, peor»

Sitio estático de control editorial y lanzamiento comercial con **Tabler** y estilo editorial propio. Diseñado para gestionar el lanzamiento de REV02.9 en KDP con un asistente guiado paso a paso.

## Funciones

- **28 pasos en 8 fases**: cada uno con 3 comprobaciones, tiempo estimado, referencia al plan y botón **Completar y siguiente**.
- Permite **dejar un paso pendiente** y retomarlo desde el tablero.
- Indicador de progreso, horas restantes y checkpoints de salida críticos.
- Calendario relativo a D0, con fecha de lanzamiento opcional.
- Panel de experimentos comerciales con evidencia y estado.
- Indicadores manuales de Kindle, papel, clics, visitas y gastos.
- Tema claro/oscuro, vistas adaptadas a móvil.
- Progreso, notas y métricas **guardados automáticamente en el navegador (localStorage)**.
- **Exportar e importar** el seguimiento como archivo JSON sin cuentas ni backend.

No publica libros ni envía mensajes, correos o compras. No hay integración automática con el panel KDP.

## Estructura

- `index.html`: estructura, navegación y referencias CSS/JS.
- `assets/style.css`: diseño visual responsivo y colores editoriales.
- `assets/app.js`: wizard, almacenamiento y vistas, sin dependencias JS externas.
- `data.js`: 28 tareas y 7 experimentos vinculados al plan maestro de marketing.
- `.github/workflows/deploy-book-campaign-pages.yml`: publicación opcional mediante GitHub Actions.

Utiliza `@tabler/core@1.6.1` vía jsDelivr para CSS (MIT), con estilos propios encima. No se ha copiado un panel de administración completo ni hay necesidad de compilar con Node.

## Cómo habilitar GitHub Pages

1. Abrir [Settings → Pages](https://github.com/vsalesa/books/settings/pages).
2. En **Build and deployment**, elegir **Source: GitHub Actions**.
3. Abrir la pestaña **Actions** y ejecutar `Publicar centro de campaña en GitHub Pages` si no se ha disparado con el commit.
4. Si el despliegue funciona, consultar la URL que publica el paso `deploy` en la ejecución.

La ruta habitual de un sitio de proyecto sería `https://vsalesa.github.io/books/`, **pero no se debe considerar publicada ni funcional sin comprobar el deployment**.

**Atención:** el repositorio `vsalesa/books` es privado según GitHub el 30/11/2026. La disponibilidad de Pages para repositorios privados depende del plan y de los permisos. **Un sitio GitHub Pages puede quedar públicamente accesible aunque el repositorio sea privado.** No colocar claves, correos personales, listas de contactos ni los archivos completos del manuscrito en `docs/`. El sitio no copia notas personales a GitHub.

## Privacidad, seguridad y continuidad

- Los datos introducidos se guardan en **ese navegador y dispositivo**, no en el repositorio ni en otros equipos.
- Si se borran los datos del navegador, el progreso puede desaparecer. Utilizar periódicamente **Exportar progreso** y guardar el JSON de forma privada.
- El botón **Importar** restaura una copia anterior y reemplaza el progreso del navegador tras confirmación.
- Las métricas se introducen a mano; no se suponen ventas inexistentes.
- No se ejecutan acciones comerciales, publicaciones ni contacto con terceros.
- La pantalla no debe considerarse evidencia de aprobación material si se marcaron checks sin completar realmente las pruebas.
- El bloque GO/NO-GO requiere S01–S06 y S18–S20, además de aprobación editorial real.

## Pruebas iniciales

El código JS de ambas piezas se ha validado sintácticamente. Se realizó una prueba de arranque con un DOM simulado y otra de marcar S01 con tres checks y pasar a S02; esto **no equivale a una prueba visual completa en navegador real**. Probar con Chrome/Safari/Firefox, móvil y teclado antes del uso diario.

## Referencias

- [Plan maestro 90 días](../cuanto-mejor-peor/marketing/PLAN_MAESTRO_COMERCIAL_2026/PLAN_MAESTRO_90_DIAS.md)
- [Experimentos](../cuanto-mejor-peor/marketing/PLAN_MAESTRO_COMERCIAL_2026/TABLERO_DE_EXPERIMENTOS.md)
- [Kit comercial](../cuanto-mejor-peor/marketing/PLAN_MAESTRO_COMERCIAL_2026/KIT_COMERCIAL_Y_MENSAJES.md)

## Copyright del diseño

Plantilla CSS Tabler © sus colaboradores, [MIT](https://github.com/tabler/tabler/blob/dev/LICENSE). El contenido editorial y adaptación de interfaz corresponde a este proyecto.
