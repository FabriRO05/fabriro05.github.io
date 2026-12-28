# Portafolio de Fabrizio Rossato

Portafolio personal de **Desarrollador Full Stack**, hecho con [Reflex](https://reflex.dev) (Python). Muestra mi perfil, tecnologías, proyectos, experiencia y formación en una página web de diseño oscuro con detalles en azul.

🌐 **Demo:** _(agregar acá el link de Vercel cuando esté publicado)_

## Secciones

- **Encabezado:** foto, cargo, ubicación y enlaces (email, CV, GitHub, LinkedIn).
- **Sobre mí**
- **Tecnologías:** agrupadas por categoría (Frontend, Backend, Bases de datos, Herramientas).
- **Proyectos:** tarjetas con imagen, descripción, tecnologías y enlaces, en 3 columnas en escritorio y 1 en celular.
- **Experiencia** y **Formación**

## Tecnologías

- Python
- Reflex (frontend y estructura de la página)
- Radix UI (componentes que usa Reflex)
- Devicon (iconos de tecnologías)

## Ejecutar en local

Requisitos: Python 3.10 o superior.

```bash
# 1. Crear y activar el entorno virtual
python -m venv venv

# Windows (PowerShell)
.\venv\Scripts\Activate.ps1
# macOS / Linux
source venv/bin/activate

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. Iniciar la aplicación
reflex run
```

Luego abrir <http://localhost:3000>.

## Personalizar el contenido

Todo el contenido está en un único archivo: [`assets/data/data.json`](assets/data/data.json). No hace falta tocar el código para cambiar textos, enlaces, tecnologías o proyectos.

Para agregar un proyecto, copiar un bloque dentro de `"projects"`:

```json
{
    "icon": "code",
    "title": "Nombre del proyecto",
    "subtitle": "No se muestra en las tarjetas de proyecto",
    "description": "Qué hace el proyecto y qué parte desarrollé.",
    "technologies": [
        { "icon": "devicon-python-plain", "name": "Python" }
    ],
    "image": "/project_6.jpg",
    "url": "https://github.com/usuario/repositorio",
    "github": "https://github.com/usuario/repositorio"
}
```

| Campo | Descripción |
| --- | --- |
| `icon` | Icono [Lucide](https://lucide.dev/icons) que se ve si el proyecto no tiene imagen. |
| `technologies[].icon` | Clase de [Devicon](https://devicon.dev), por ejemplo `devicon-react-plain`. Puede ir vacío. |
| `image` | Archivo dentro de `assets/` (por ejemplo `/project_6.jpg`). Si queda en `""`, se muestra un bloque azul con el icono. |
| `url` / `github` | Enlaces de los botones "Ver" y "Código". Con `""` el botón no aparece. |

Las imágenes de proyecto se muestran en formato apaisado (aprox. 16:9). Conviene usar imágenes de ese formato para que no se recorten.

## Estructura

```text
.
├── assets/
│   ├── data/
│   │   ├── data.json        # Contenido del portafolio
│   │   ├── miCv.pdf         # CV descargable
│   │   └── perfil.jpg       # Foto de perfil
│   └── project_*.jpg        # Imágenes de los proyectos
├── portafolio/
│   ├── components/          # Componentes reutilizables (tarjetas, botones, títulos)
│   ├── views/               # Secciones de la página
│   ├── styles/              # Colores, tamaños y estilos globales
│   ├── data.py              # Carga y modelos de data.json
│   └── portafolio.py        # Página principal y tema
├── rxconfig.py
└── requirements.txt
```

## Despliegue

El proyecto incluye `vercel.json` y `build.sh` para publicarlo en [Vercel](https://vercel.com):

1. Subir el repositorio a GitHub.
2. En Vercel, **Add New → Project** e importar el repositorio.
3. Dejar la configuración por defecto y hacer **Deploy**.

Cada `git push` a `main` actualiza la página automáticamente.

## Créditos

Basado en la plantilla [portafolio-template](https://github.com/mouredev/portafolio-template) de MoureDev, con rediseño de estilos, secciones y contenido propios.

## Contacto

- Email: fabriziorossato05@gmail.com
- LinkedIn: [Fabrizio Rossato](https://www.linkedin.com/in/fabrizio-rossato-269ba4439)
- GitHub: [FabriRO05](https://github.com/FabriRO05)
