using Microsoft.AspNetCore.Mvc;
using PideYa.Services;

namespace PideYa.Controllers;

public sealed class MenuController(IMenuService menuService) : Controller
{
    [HttpGet]
    public IActionResult Index()
    {
        return View(menuService.ObtenerActivos());
    }
}
