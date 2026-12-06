---
type: Material
namespace: Autodesk.Revit.DB
version: 2026
members: 24
tags: [revit-api, class]
---

# Material

`Autodesk.Revit.DB.Material` · Revit 2026 · 24 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | ClearMaterialAspect | — | `public void ClearMaterialAspect ( MaterialAspect aspect )` |
| Method | Create | — | `public static ElementId Create ( Document document , string name )` |
| Method | Duplicate | — | `public Material Duplicate ( string name )` |
| Method | IsMaterialOrValidDefault | — | `public static bool IsMaterialOrValidDefault ( Element pElem , ElementId materialId )` |
| Method | IsNameUnique | — | `public static bool IsNameUnique ( Document aDocument , string name )` |
| Method | SetMaterialAspectByPropertySet | — | `public void SetMaterialAspectByPropertySet ( MaterialAspect aspect , ElementId propertySetId )` |
| Property | AppearanceAssetId | — | `public ElementId AppearanceAssetId { get ; set ; }` |
| Property | Color | — | `public Color Color { get ; set ; }` |
| Property | CutBackgroundPatternColor | — | `public Color CutBackgroundPatternColor { get ; set ; }` |
| Property | CutBackgroundPatternId | — | `public ElementId CutBackgroundPatternId { get ; set ; }` |
| Property | CutForegroundPatternColor | — | `public Color CutForegroundPatternColor { get ; set ; }` |
| Property | CutForegroundPatternId | — | `public ElementId CutForegroundPatternId { get ; set ; }` |
| Property | MaterialCategory | — | `public string MaterialCategory { get ; set ; }` |
| Property | MaterialClass | — | `public string MaterialClass { get ; set ; }` |
| Property | Shininess | — | `public int Shininess { get ; set ; }` |
| Property | Smoothness | — | `public int Smoothness { get ; set ; }` |
| Property | StructuralAssetId | — | `public ElementId StructuralAssetId { get ; set ; }` |
| Property | SurfaceBackgroundPatternColor | — | `public Color SurfaceBackgroundPatternColor { get ; set ; }` |
| Property | SurfaceBackgroundPatternId | — | `public ElementId SurfaceBackgroundPatternId { get ; set ; }` |
| Property | SurfaceForegroundPatternColor | — | `public Color SurfaceForegroundPatternColor { get ; set ; }` |
| Property | SurfaceForegroundPatternId | — | `public ElementId SurfaceForegroundPatternId { get ; set ; }` |
| Property | ThermalAssetId | — | `public ElementId ThermalAssetId { get ; set ; }` |
| Property | Transparency | — | `public int Transparency { get ; set ; }` |
| Property | UseRenderAppearanceForShading | — | `public bool UseRenderAppearanceForShading { get ; set ; }` |