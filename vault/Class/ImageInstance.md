---
type: ImageInstance
namespace: Autodesk.Revit.DB
version: 2026
members: 12
tags: [revit-api, class]
---

# ImageInstance

`Autodesk.Revit.DB.ImageInstance` · Revit 2026 · 12 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Create | — | `public static ImageInstance Create ( Document document , View view , ElementId imageTypeId , ImagePlacementOptions placementOptions )` |
| Method | GetLocation | — | `public XYZ GetLocation ( BoxPlacement placementPoint )` |
| Method | IsValidView | — | `public static bool IsValidView ( View view )` |
| Method | SetLocation | — | `public void SetLocation ( XYZ newLocation , BoxPlacement placementPoint )` |
| Property | CanHaveSnaps | — | `public bool CanHaveSnaps { get ; }` |
| Property | DrawLayer | — | `public DrawLayer DrawLayer { get ; set ; }` |
| Property | EnableSnaps | — | `public bool EnableSnaps { get ; set ; }` |
| Property | Height | — | `public double Height { get ; set ; }` |
| Property | HeightScale | — | `public double HeightScale { get ; set ; }` |
| Property | LockProportions | — | `public bool LockProportions { get ; set ; }` |
| Property | Width | — | `public double Width { get ; set ; }` |
| Property | WidthScale | — | `public double WidthScale { get ; set ; }` |