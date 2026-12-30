# Horus · Luis Escobedo

Portafolio de operaciones e infraestructura de TI con enfoque en ciberseguridad. Reúne mi experiencia en soporte regional, automatización y monitoreo, mis proyectos de desarrollo y una selección de publicaciones técnicas.

[LinkedIn](https://www.linkedin.com/in/luis-alberto-escobedo-juan/) · [GitHub](https://github.com/LuisHorus) · [Descargar CV en PDF](Luis_Escobedo_Analista_TI.pdf)

![Portada de Horus con el perfil profesional de Luis Escobedo](docs/portada.png)

## Qué puedes explorar

- **Experiencia y logros.** Casos de monitoreo ambiental con Raspberry Pi, gestión de accesos, automatización con n8n y coordinación de cambios.
- **Proyectos.** Filtros para separar trabajos personales de ejercicios de cursos, con enlaces a demostraciones y repositorios.
- **¿Sabías que…?** Cinco lecturas breves sobre filtraciones, contraseñas, redes públicas, esteganografía y riesgos.

![Sección de publicaciones con el artículo sobre filtraciones abierto](docs/publicaciones.png)

## Ejecutar en local

Necesitas Python 3.14 y Git. En macOS o Linux, ejecuta los siguientes comandos. Si ya tienes el repositorio, empieza en su directorio y omite la clonación.

```bash
git clone https://github.com/LuisHorus/portafolio-web.git
cd portafolio-web
python3.14 -m venv .venv314
source .venv314/bin/activate
python -m pip install -r requirements.txt
python -m flask --app app run --port 5050
```

Abre [el portafolio local](http://127.0.0.1:5050). Detén el servidor con Ctrl+C. Para ejecutar las pruebas desde el entorno virtual, usa `python -m unittest -v`.

## Cómo funciona

Flask renderiza una sola página con Jinja. El contenido está disponible en el HTML inicial. JavaScript controla el menú móvil, el filtro de proyectos y el tema, que se conserva en `localStorage`. Las publicaciones usan elementos HTML desplegables. El sitio funciona sin base de datos.

| Archivo | Función |
| --- | --- |
| `app.py` | Rutas, descarga del PDF, cabeceras HTTP y mapa del sitio |
| `templates/index.html` | Contenido, metadatos sociales y datos estructurados |
| `static/css/style.css` | Diseño adaptable y temas claro y oscuro |
| `static/js/main.js` | Navegación y preferencias del visitante |
| `static/img/` | Retrato, ilustraciones, icono y tarjeta social |
| `render.yaml` | Configuración de despliegue con Gunicorn |
| `test_app.py` | Pruebas de metadatos, rutas y descarga |

## Despliegue y buscadores

El servicio de Render instala las dependencias con `pip install -r requirements.txt` y arranca con `gunicorn app:app`. Mantén `FLASK_DEBUG=false` en producción.

La aplicación toma el dominio de `RENDER_EXTERNAL_URL`. Si usas un dominio propio, configura `SITE_URL` con el origen HTTPS, sin ruta ni parámetros. Esta variable tiene prioridad. Verifica que la página pública y la [tarjeta social de 1200 × 630](static/img/horus-social.png) estén disponibles antes de compartir el enlace.

| Ruta | Comportamiento |
| --- | --- |
| `/` | Perfil, descripción y, con dominio configurado, URL canónica, imagen social y JSON-LD de tipo ProfilePage |
| `/robots.txt` | Permite el rastreo y anuncia el mapa cuando hay un dominio configurado |
| `/sitemap.xml` | Contiene la página principal. Devuelve 404 sin dominio configurado |
| `/descargar-cv` | Descarga el PDF con una indicación de no indexación |

El CV es público. La instrucción `noindex` de la descarga no restringe el acceso ni se aplica a las copias de GitHub. Para actualizarlo, reemplaza `Luis_Escobedo_Analista_TI.pdf` y revisa los datos de contacto antes de publicar.

Las vistas previas de algunos proyectos se solicitan a `image.thum.io`. Las imágenes de la portada y las publicaciones se sirven desde el propio sitio.

## Seguridad

Consulta la [revisión preventiva de seguridad](docs/seguridad.md) para conocer el alcance, los controles comprobados y las verificaciones pendientes en producción.
