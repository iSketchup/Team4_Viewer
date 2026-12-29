using CommunityToolkit.Mvvm.ComponentModel;
using map_viewer.Models;

namespace map_viewer.ViewModels;

public partial class MainViewModel : ViewModelBase
{
    [ObservableProperty] public partial string Greeting { get; set; } = "Welcome to Avalonia!";

    public GridMap Map { get; } = TestMap.CreateSmallMap();
    
}