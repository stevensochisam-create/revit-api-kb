---
type: DisplacementPath
namespace: Autodesk.Revit.DB
version: 2026
members: 6
tags: [revit-api, class]
---

# DisplacementPath

`Autodesk.Revit.DB.DisplacementPath` · Revit 2026 · 6 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Create | — | `public static ElementId Create ( Document aDoc , DisplacementElement displacementElement , Reference reference , double param )` |
| Method | IsValidParam | — | `public static bool IsValidParam ( double param )` |
| Method | IsValidReference | — | `public static bool IsValidReference ( DisplacementElement displacementElement , Reference reference )` |
| Method | SetAnchorPoint | — | `public void SetAnchorPoint ( DisplacementElement displacementElement , Reference reference , double param )` |
| Property | AncestorIdx | — | `public int AncestorIdx { get ; set ; }` |
| Property | PathStyle | — | `public DisplacementPathStyle PathStyle { get ; set ; }` |