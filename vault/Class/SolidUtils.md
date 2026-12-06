---
type: SolidUtils
namespace: Autodesk.Revit.DB
version: 2026
members: 8
tags: [revit-api, class]
---

# SolidUtils

`Autodesk.Revit.DB.SolidUtils` · Revit 2026 · 8 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Clone | — | `public static Solid Clone ( Solid solid )` |
| Method | ComputeIsGeometricallyClosed | — | `public static bool ComputeIsGeometricallyClosed ( Solid geometry )` |
| Method | ComputeIsTopologicallyClosed | — | `public static bool ComputeIsTopologicallyClosed ( Solid geometry )` |
| Method | CreateTransformed | — | `public static Solid CreateTransformed ( Solid solid , Transform transform )` |
| Method | FindAllEdgeEndPointsAtVertex | — | `public static IList < EdgeEndPoint > FindAllEdgeEndPointsAtVertex ( EdgeEndPoint edgeEndPoint )` |
| Method | IsValidForTessellation | — | `public static bool IsValidForTessellation ( Solid solidOrShell )` |
| Method | SplitVolumes | — | `public static IList < Solid > SplitVolumes ( Solid solid )` |
| Method | TessellateSolidOrShell | — | `public static TriangulatedSolidOrShell TessellateSolidOrShell ( Solid solidOrShell , SolidOrShellTessellationControls tessellationControls )` |