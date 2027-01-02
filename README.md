# Team4 Viewer
Desktop-Programm, das Karten des TurtleBot3 als Raster anzeigt.

## Aktueller Stand
- Zeigt eine Testkarte an (weiß = frei, schwarz = belegt, grau = unbekannt)
- Noch offen: Kartenliste und Karten vom Backend laden, Karteninfos anzeigen, ViewModels einbinden

## Installation
1. .NET SDK 11 installieren
2. Repository klonen:
```
git clone https://github.com/iSketchup/Team4_Viewer.git
```

## Start
Im Ordner `Team4_Viewer`:
```
dotnet run --project src/map_viewer/map_viewer
```

## Beispiel
Nach dem Start öffnet sich ein Fenster mit einer Testkarte: zwei Räume und ein Gang von oben gesehen. Wände und Möbel sind schwarz, freie Flächen sind weiß und unbekannte Flächen sind grau.

![Testkarte im Viewer](assets/pictures/room_map.png)

## Warum C# und Avalonia?
C# kennen wir bereits aus dem Unterricht. Mit Avalonia kann man Desktop-Programme für Windows, Linux und macOS entwickeln und der Viewer läuft ohne ROS. Außerdem lässt sich das Kartenraster mit einem eigenen Control direkt zeichnen. Außerdem unterstützt Avalonia das MVVM-Muster, mit dem Daten (Model) und Anzeige (View) getrennt bleiben.

## Quellen und Hilfsmittel
- Avalonia Docs, MVVM: https://docs.avaloniaui.net/docs/fundamentals/the-mvvm-pattern (abgerufen am 28.12.2026)
- Avalonia Docs, Custom-drawn controls: https://docs.avaloniaui.net/docs/custom-controls/custom-drawn-controls (abgerufen am 29.12.2026)
- Claude (KI): Erklärungen, Codebeispiele, Testkarte


