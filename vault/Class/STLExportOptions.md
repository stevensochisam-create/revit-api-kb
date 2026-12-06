---
type: STLExportOptions
namespace: Autodesk.Revit.DB
version: 2026
members: 19
tags: [revit-api, class]
---

# STLExportOptions

`Autodesk.Revit.DB.STLExportOptions` · Revit 2026 · 19 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | STLExportOptions | — | `` |
| Constructor | STLExportOptions | — | `public STLExportOptions ()` |
| Constructor | STLExportOptions(ExportResolution) | — | `public STLExportOptions ( ExportResolution resolutionType )` |
| Method | IsGridAspectRatioSet | — | `public bool IsGridAspectRatioSet ()` |
| Method | IsMaxEdgeLengthSet | — | `public bool IsMaxEdgeLengthSet ()` |
| Method | IsNormalToleranceSet | — | `public bool IsNormalToleranceSet ()` |
| Method | IsSurfaceToleranceSet | — | `public bool IsSurfaceToleranceSet ()` |
| Method | IsValidForGridAspectRatio | — | `public static bool IsValidForGridAspectRatio ( double value )` |
| Method | IsValidForMaxEdgeLength | — | `public static bool IsValidForMaxEdgeLength ( double value )` |
| Method | IsValidForNormalTolerance | — | `public static bool IsValidForNormalTolerance ( double value )` |
| Method | IsValidForSurfaceTolerance | — | `public static bool IsValidForSurfaceTolerance ( double value )` |
| Method | SetTessellationSettings | — | `public void SetTessellationSettings ( ExportResolution resolutionType )` |
| Property | ExportBinary | — | `public bool ExportBinary { get ; set ; }` |
| Property | ExportColor | — | `public bool ExportColor { get ; set ; }` |
| Property | GridAspectRatio | — | `public double GridAspectRatio { get ; set ; }` |
| Property | MaxEdgeLength | — | `public double MaxEdgeLength { get ; set ; }` |
| Property | NormalTolerance | — | `public double NormalTolerance { get ; set ; }` |
| Property | SurfaceTolerance | — | `public double SurfaceTolerance { get ; set ; }` |
| Property | TargetUnit | — | `public ExportUnit TargetUnit { get ; set ; }` |