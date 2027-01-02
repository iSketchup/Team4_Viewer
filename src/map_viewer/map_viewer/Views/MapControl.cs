using Avalonia;
using Avalonia.Controls;
using Avalonia.Media;
using map_viewer.Models;

namespace map_viewer.Views;

/// <summary>
/// Zeichnet eine Karte als ein grafisches Raster.
/// </summary>
public class MapControl : Control
{
    private readonly GridMap _map = TestMap.CreateRoomMap();
    private readonly int _cellSize = 20;
    
    /// <summary>
    /// Wählt die Farbe für den Wert einer Zelle.
    /// </summary>
    /// <param name="value">Wert der Zelle, -1 oder 0 bis 100</param>
    /// <returns>Die Farbe zum Zeichnen als IBrush.</returns>
    private static IBrush GetBrush(int value)
    {
        if (value < 0)
            return Brushes.Gray;
        if (value == 0)
            return Brushes.White;
        if (value == 100)
            return Brushes.Black;
        return Brushes.DarkOrchid; // TODO: Graustufen für Werte zwischen 0 und 100
    }

    /// <summary>
    /// Zeichnet den Inhalt. Avalonia ruft diese Funktion selbst auf.
    /// </summary>
    /// <param name="context">Zeichenfläche</param>
    public override void Render(DrawingContext context)
    {
        base.Render(context);
        
        for (int y = 0; y < _map.Height; y++)
        {
            for (int x = 0; x < _map.Width; x++)
            {
                int value = _map.GetCell(x, y);
                
                // x, y, Breite, Höhe in Pixel
                context.FillRectangle(GetBrush(value), new Rect(x*_cellSize, y*_cellSize, _cellSize, _cellSize));
            }
        }
    }
    
    
}