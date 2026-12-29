using Avalonia.Controls;
using Avalonia.Media;

namespace map_viewer.Views;

/// <summary>
/// Zeichnet eine Karte als ein grafisches Raster.
/// </summary>
public class MapControl : Control
{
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
}