# Horus · Revisión preventiva de seguridad

**29 de diciembre de 2026 · Entorno local · Python 3.14.5**

## Resultado

El sitio pasó siete pruebas automatizadas. La revisión cubrió la configuración de Flask, las rutas públicas, los recursos de la plantilla, los paquetes del entorno local y los archivos de configuración de despliegue. Se usaron como referencia las categorías A02 y A03 del [OWASP Top 10 de 2025](https://owasp.org/Top10/2025/). El resultado no acredita cumplimiento integral ni cubre la infraestructura de producción.

El portafolio sirve contenido público. No implementa cuentas de usuario, formularios de captura, base de datos ni operaciones de escritura. El navegador conserva la preferencia de tema. Las pruebas usaron el cliente local de Flask. No se realizaron pruebas de intrusión ni se consultó el servicio desplegado.

## Controles y decisiones

| Área | Observación inicial | Cambio y evidencia |
| --- | --- | --- |
| Entorno | El servidor local utilizaba Python 3.9.6, rama [fuera de soporte](https://devguide.python.org/versions/). | Se probó Python 3.14.5 en un entorno independiente. El archivo `.python-version` solicita la rama 3.14 para Render. |
| Recursos | La política de contenido permitía estilos en línea e imágenes de tipo data. | Se eliminó ese permiso. La política parte de una denegación predeterminada. Scripts y estilos se sirven desde el sitio. Las imágenes también admiten el proveedor de miniaturas. |
| Navegación | El sitio permitía su inclusión en marcos del mismo origen y carecía de restricciones explícitas sobre la base de URL y el envío de formularios. | Se configuraron `frame-ancestors 'none'`, `X-Frame-Options: DENY`, `base-uri 'none'` y `form-action 'none'`. Si se incorpora un formulario habrá que revisar esta última directiva. |
| Privacidad | La navegación externa podía comunicar el origen del portafolio. | Se configuró `Referrer-Policy: no-referrer`. El navegador sigue contactando directamente con image.thum.io y ese proveedor puede recibir la IP del visitante. |
| Descarga | El CV se ofrece de forma pública y está incluido en el repositorio. | La ruta utiliza un nombre fijo y devuelve el PDF con `noindex`. Cualquier persona con el enlace puede descargarlo. La copia en GitHub es independiente. |
| Despliegue | El archivo render.yaml desactiva la depuración y usa Gunicorn. | Gunicorn aceptó la configuración local. Falta comprobar el entorno efectivo del servicio. |

La [guía de OWASP sobre CSP](https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html) orientó la selección de directivas. Se comprobaron las cabeceras en HTML, CSS, PDF, robots.txt, sitemap.xml y una respuesta 404. Las pruebas también verifican los metadatos, el bloqueo de POST en las cuatro rutas de aplicación y los enlaces que abren otra pestaña.

## Dependencias

Se consultó el campo `vulnerabilities` de la [API de versiones de PyPI](https://docs.pypi.org/api/json/) para los 11 paquetes del entorno anterior y los 9 del nuevo. No se devolvieron avisos activos para esas versiones en la fecha de revisión. La consulta excluyó las herramientas de instalación y el sistema operativo. Los avisos pueden cambiar y la resolución de dependencias indirectas puede variar entre instalaciones.

| Paquetes comprobados en Python 3.14 | Versiones |
| --- | --- |
| Flask, Gunicorn, Werkzeug | 3.1.3, 23.0.0, 3.1.9 |
| Jinja2, MarkupSafe, itsdangerous | 3.1.6, 3.0.4, 2.2.0 |
| blinker, click, packaging | 1.9.0, 8.5.1, 26.4 |

## Repetir las comprobaciones locales

Desde la raíz del repositorio, con el entorno del [README](../README.md) activado, ejecuta

```bash
python --version
python -m pip check
python -m pip freeze
python -m unittest -v
gunicorn --check-config app:app
```

El resultado esperado es compatibilidad entre dependencias, siete pruebas aprobadas y salida satisfactoria de Gunicorn. Estos comandos no actualizan la consulta de avisos de PyPI.

## Antes de publicar y después del despliegue

1. Confirmar que los datos del CV y las imágenes originales son adecuados para distribución pública. Si se quiere evitar el contacto de los visitantes con terceros, sustituir las miniaturas remotas por capturas locales.
2. Confirmar en Render la versión efectiva de Python y los paquetes instalados. [Render da prioridad a PYTHON_VERSION](https://render.com/docs/python-version) sobre el archivo del repositorio. Mantener desactivada la depuración.
3. Tras el despliegue, comprobar HTTPS, redirección de HTTP, certificado, cabeceras finales y descarga del CV. Evaluar HSTS una vez confirmada la disponibilidad permanente de HTTPS para el dominio.
4. Revisar avisos de dependencias en cada actualización y repetir las pruebas. Si cambian los recursos externos o se agrega un formulario, actualizar la política y sus pruebas.
