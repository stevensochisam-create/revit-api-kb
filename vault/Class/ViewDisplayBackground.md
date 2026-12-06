---
type: ViewDisplayBackground
namespace: Autodesk.Revit.DB
version: 2026
members: 15
tags: [revit-api, class]
---

# ViewDisplayBackground

`Autodesk.Revit.DB.ViewDisplayBackground` · Revit 2026 · 15 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CreateGradient | — | `public static ViewDisplayBackground CreateGradient ( Color skyColor , Color horizonColor , Color groundColor )` |
| Method | CreateImage | — | `public static ViewDisplayBackground CreateImage ( string imagePath , ViewDisplayBackgroundImageFlags flags , UV imageOffsets , UV imageScales )` |
| Method | CreateSky | — | `public static ViewDisplayBackground CreateSky ()` |
| Method | Dispose | — | `public void Dispose ()` |
| Property | BackgroundColor | — | `public Color BackgroundColor { get ; }` |
| Property | GroundColor | — | `public Color GroundColor { get ; }` |
| Property | HorizontalImageOffset | — | `public double HorizontalImageOffset { get ; }` |
| Property | HorizontalImageScale | — | `public double HorizontalImageScale { get ; }` |
| Property | ImageFlags | — | `public ViewDisplayBackgroundImageFlags ImageFlags { get ; }` |
| Property | ImagePath | — | `public string ImagePath { get ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | SkyColor | — | `public Color SkyColor { get ; }` |
| Property | Type | — | `public ViewDisplayBackgroundType Type { get ; }` |
| Property | VerticalImageOffset | — | `public double VerticalImageOffset { get ; }` |
| Property | VerticalImageScale | — | `public double VerticalImageScale { get ; }` |