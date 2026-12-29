namespace map_viewer.Models;
/// <summary>
/// Liefert vorübergehend erfundene Kartendaten zum Testen
/// </summary>
public static class TestMap
{
    /// <summary>
    /// Erstellt eine kleine 3x3 Testkarte
    /// </summary>
    /// <returns>Die fertige Testkarte</returns>
    public static GridMap CreateSmallMap()
    {
        int[] data = 
        [
            0, 100, 0, 
            100, -1, 50, 
            -1, 0, 100
        ];
        
        return new GridMap("TestMap", 3, 3, data);
    }
}