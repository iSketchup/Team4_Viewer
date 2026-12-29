namespace map_viewer.Models;

/// <summary>
/// Speichert eine Rasterkarte mit Breite, Höhe und Zellwerten als eindimensionales Array.
/// </summary>
public class GridMap
{
    public string Name { get; set; }
    public int Width { get; set; }
    public int Height { get; set; }
    public int[] Data { get; set; }

    public GridMap(string name, int width, int height, int[] data)
    {
        Name = name;
        Width = width;
        Height = height;
        Data = data;
    }

    /// <summary>
    /// Gibt den Wert einer Zelle der Karte zurück.
    /// </summary>
    /// <param name="x">Spalte, beginnt mit 0</param>
    /// <param name="y">Zeile, beginnt mit 0</param>
    /// <returns>-1 = unbekannt, sonst 0 (frei) bis 100 (belegt)</returns>
    public int GetCell(int x, int y)
    {
        // gesuchte Zeile mal die Anzahl Werte in einer Zeile, weil Data kein Array sondern eine Liste ist
        return Data[y * Width + x];
    }
}
