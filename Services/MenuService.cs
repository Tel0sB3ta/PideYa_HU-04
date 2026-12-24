using PideYa.Models;

namespace PideYa.Services;

// Instancia compartida durante toda la ejecución de la aplicación.
public sealed class MenuService : IMenuService
{
    private readonly object _sync = new();

    private readonly List<Producto> _productos =
    [
        new(1, "Café americano", 12.00m, true),
        new(2, "Sándwich de pollo", 25.00m, true),
        new(3, "Ensalada de frutas", 18.50m, true),
        new(4, "Jugo de naranja", 10.00m, false),
        new(5, "Galleta de avena", 7.50m, true)
    ];

    public IReadOnlyList<Producto> ObtenerTodos()
    {
        lock (_sync)
            return _productos.ToArray();
    }

    public IReadOnlyList<Producto> ObtenerActivos()
    {
        lock (_sync)
            return _productos.Where(p => p.Activo).ToArray();
    }

    public Producto? CambiarEstado(int id)
    {
        lock (_sync)
        {
            int indice = _productos.FindIndex(p => p.Id == id);
            if (indice == -1)
                return null;

            Producto anterior = _productos[indice];
            Producto actualizado = anterior with { Activo = !anterior.Activo };
            _productos[indice] = actualizado;
            return actualizado;
        }
    }
}
