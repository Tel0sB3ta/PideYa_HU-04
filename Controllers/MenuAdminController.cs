using Microsoft.AspNetCore.Mvc;
using PideYa.Services;

namespace PideYa.Controllers;

public sealed class MenuAdminController(IMenuService menuService) : Controller
{
    [HttpGet]
    public IActionResult Index()
    {
        return View(menuService.ObtenerTodos());
    }

    [HttpPost]
    [ValidateAntiForgeryToken]
    public IActionResult CambiarEstado(int id)
    {
        var producto = menuService.CambiarEstado(id);
        if (producto is null)
            return NotFound();

        TempData["Mensaje"] = producto.Activo
            ? $"{producto.Nombre} fue activado."
            : $"{producto.Nombre} fue desactivado.";

        return RedirectToAction(nameof(Index));
    }
}
