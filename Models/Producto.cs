namespace PideYa.Models;

// Un producto es un valor inmutable; al cambiar su estado se sustituye el registro.
public sealed record Producto(int Id, string Nombre, decimal Precio, bool Activo);
