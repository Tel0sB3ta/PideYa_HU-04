using PideYa.Models;

namespace PideYa.Services;

public interface IMenuService
{
    IReadOnlyList<Producto> ObtenerTodos();
    IReadOnlyList<Producto> ObtenerActivos();
    Producto? CambiarEstado(int id);
}
