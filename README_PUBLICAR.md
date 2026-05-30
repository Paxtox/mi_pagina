# Publicar gratis el portfolio

Este portfolio es un sitio estático. Podés publicarlo gratis con GitHub Pages.

## Probar descargas en tu PC

Si abrís `index.html` como archivo local (`file://`), algunos navegadores pueden bloquear descargas de `.pbix`, `.xlsm` o `.zip`.
Para probarlo como sitio web local, ejecutá el servidor incluido desde la carpeta `portfolio` y abrí:

`python server.py`

`http://127.0.0.1:8765/index.html`

Ese servidor fuerza las descargas dentro de `downloads/`.

## Opción recomendada: GitHub Pages

1. Crear un repositorio nuevo en GitHub, por ejemplo `portfolio-ignacio-gimenez`.
2. Subir todo el contenido de esta carpeta `portfolio`.
3. En GitHub, entrar a `Settings > Pages`.
4. En `Build and deployment`, elegir `Deploy from a branch`.
5. Seleccionar la rama `main` y la carpeta `/root`.
6. Guardar. GitHub va a generar una URL gratis del estilo `https://tu-usuario.github.io/portfolio-ignacio-gimenez/`.

## Archivos incluidos

- `index.html`: página principal.
- `styles.css`: diseño responsive.
- `script.js`: cambio de idioma ES/EN.
- `downloads/`: CV y archivos descargables de proyectos Power BI, Excel, SQL y Python/Django.
- `assets/`: imágenes usadas por la página.

## Proyectos cargados y orden visible

1. Excel / Power Query: `base_excel_power_query_IgnacioGimenez.xlsm`.
2. SQL: `sql_concesionaria_motos_proyecto_final.pdf` y `sql_concesionaria_motos_scripts_inserts.pdf`.
3. Power BI entrega final: `power_bi_entrega_final.pbix`.
4. Power BI Tabla Data: `tabla_data_IgnacioGimenez.pbix`.
5. Python / Django: `proyecto_django_python.zip`.
