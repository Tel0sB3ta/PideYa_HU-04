# PideYa — HU-04

Aplicación académica en ASP.NET Core MVC para activar o desactivar productos de una cafetería y mostrar al estudiante únicamente los productos activos.

## Requisitos

- SDK de .NET 10.
- VS Code, Visual Studio u otro editor de código (opcional).

## Ejecutar

Desde la carpeta que contiene `PideYa.csproj`:

```bash
dotnet restore
dotnet build
dotnet run --no-launch-profile --urls http://localhost:5080
```

- Administración: <http://localhost:5080/MenuAdmin/Index>
- Menú del estudiante: <http://localhost:5080/Menu/Index>

El proyecto fue creado con `dotnet new mvc --name PideYa --framework net10.0 --no-https`. La lista en memoria se inicializa con cinco productos de ejemplo y se comparte entre los controladores mediante un servicio singleton. Al reiniciar la aplicación, los datos regresan a su estado inicial. No requiere base de datos ni paquetes NuGet adicionales.

## Organización

```text
Controllers/  # Acciones HTTP y coordinación
Models/       # Entidad Producto
Services/     # Lista en memoria y reglas de cambio de estado
Views/        # Vistas Razor y diseño compartido
wwwroot/      # Estilos de la interfaz
scripts/      # Verificaciones reproducibles
docs/         # Informe Markdown y evidencias
```

## Verificación opcional

Con la aplicación ejecutándose en su estado inicial, abrir otra terminal:

```bash
python scripts/validar_http.py
```

El script comprueba el listado administrativo, la desactivación, la redirección, el filtrado estudiantil, la reactivación y las respuestas 404, 400 y 405 de los controles.

Para reproducir las capturas del navegador, se requiere Python y Playwright:

```bash
pip install playwright
python -m playwright install chromium
python scripts/validar_ui.py
```

El script guarda las tres capturas en `docs/evidencias/` y devuelve el producto de prueba a su estado inicial. Se puede configurar otra URL con la variable de entorno `BASE_URL`.

## Subir a un repositorio

Extrae el ZIP, abre la carpeta que contiene `PideYa.csproj` y crea un repositorio remoto vacío. Sustituye la URL del siguiente ejemplo por la de tu propio repositorio:

```bash
git init
git add .
git commit -m "Implementar HU-04 en ASP.NET Core MVC"
git branch -M main
git remote add origin URL_DE_TU_REPOSITORIO
git push -u origin main
```

La aplicación es una demostración local de MVC. La autenticación y autorización por rol no forman parte del alcance de este ejercicio; en una aplicación real se debe proteger el área administrativa con el rol de encargado. Los formularios POST sí incluyen validación antifalsificación.
