# Tarea 3 – Implementación HU-04 en ASP.NET Core MVC

**Curso:** Análisis y Diseño de Sistemas 1  
**Sistema:** PideYa  
**Tecnología:** ASP.NET Core MVC · .NET 10

## 1. Historia de usuario

**HU-04:** Como encargado de cafetería, quiero activar o desactivar productos del menú, para que los estudiantes solamente consulten los productos disponibles.

## 2. Implementación

Se creó un proyecto con la plantilla `dotnet new mvc` en .NET 10. La información se mantiene en una lista compartida en memoria, administrada por un servicio singleton.

| Elemento | Responsabilidad |
|---|---|
| Modelo | La entidad `Producto` contiene identificador, nombre, precio y estado. |
| Servicio | `MenuService` obtiene todos los productos, filtra los activos y cambia el estado del producto identificado. |
| Controlador | `MenuAdminController` y `MenuController` reciben las solicitudes HTTP, consultan el servicio y seleccionan la vista o redirección correspondiente. |
| Vista | Las vistas Razor presentan los datos. La vista administrativa contiene un formulario POST por fila y la vista estudiantil presenta únicamente productos activos. |

### Flujo de cambio de estado

```mermaid
flowchart TD
    A[Encargado consulta MenuAdmin/Index] --> B[GET: lista completa]
    B --> C[Seleccionar Activar o Desactivar]
    C --> D[POST CambiarEstado id]
    D --> E{Existe producto}
    E -->|No| F[404 No encontrado]
    E -->|Sí| G[Invertir estado Activo en el servicio]
    G --> H[Redirigir a MenuAdmin/Index]
    H --> I[Mostrar lista actualizada]
    I --> J[GET Menu/Index]
    J --> K[Servicio filtra productos activos]
    K --> L[Mostrar menú estudiantil]
```

## 3. Tabla de trazabilidad HU → acción → vista

| Historia | Criterio o funcionalidad | Acción del controlador | Vista |
|---|---|---|---|
| HU-04 | Mostrar todos los productos, incluidos los inactivos. | `GET MenuAdminController.Index()` | `Views/MenuAdmin/Index.cshtml` |
| HU-04 | Activar o desactivar el producto seleccionado y redirigir. | `POST MenuAdminController.CambiarEstado(id)` | Redirección a `MenuAdmin/Index`. |
| HU-04 | Mostrar el estado y la acción disponible por fila. | `GET MenuAdminController.Index()` | `Views/MenuAdmin/Index.cshtml` |
| HU-04 | Mostrar únicamente productos activos al estudiante. | `GET MenuController.Index()` | `Views/Menu/Index.cshtml` |

## 4. Evidencias

### Captura 1 – Listado administrativo inicial

La administración muestra cinco productos: cuatro activos y uno inactivo. Cada fila presenta su estado y el botón correspondiente.

![Listado administrativo inicial](evidencias/01_menu_admin_inicial.png)

### Captura 2 – Producto desactivado

El producto Café americano cambió de Activo a Inactivo. La solicitud POST redirigió a la vista administrativa, que ahora muestra tres productos activos y dos inactivos.

![Producto desactivado](evidencias/02_producto_desactivado.png)

### Captura 3 – Menú estudiantil después del cambio

El menú estudiantil presenta exclusivamente los tres productos activos. No se muestran Café americano ni Jugo de naranja, debido a que ambos se encuentran inactivos.

![Menú estudiantil después del cambio](evidencias/03_menu_estudiantil_activos.png)

## 5. Validación

El proyecto se compiló con el SDK 10.0.100 sin errores ni advertencias. Las verificaciones HTTP y las pruebas de interfaz en Chromium finalizaron correctamente.

| Prueba | Resultado esperado |
|---|---|
| GET administrativo | Devuelve los cinco productos. |
| POST de producto activo | Invierte el estado y devuelve una redirección HTTP 302. |
| GET estudiantil | Excluye los productos inactivos. |
| POST de producto inactivo | Lo reactiva y vuelve a aparecer en el menú. |
| POST de identificador inexistente | HTTP 404. |
| POST sin token antifalsificación | HTTP 400. |
| GET sobre la acción de modificación | HTTP 405. |

La persistencia es temporal: los cinco productos regresan a su estado inicial al reiniciar el sistema. El objetivo del ejercicio es la separación MVC, por lo que no se implementó autenticación ni autorización de roles como parte de esta demostración.

## 6. Ejecución

```bash
dotnet restore
dotnet build
dotnet run --no-launch-profile --urls http://localhost:5080
```

- Menú administrativo: <http://localhost:5080/MenuAdmin/Index>
- Menú estudiantil: <http://localhost:5080/Menu/Index>

