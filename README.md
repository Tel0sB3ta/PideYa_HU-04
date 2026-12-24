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

