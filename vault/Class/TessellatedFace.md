---
type: TessellatedFace
namespace: Autodesk.Revit.DB
version: 2026
members: 7
tags: [revit-api, class]
---

# TessellatedFace

`Autodesk.Revit.DB.TessellatedFace` · Revit 2026 · 7 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | TessellatedFace | — | `` |
| Constructor | TessellatedFace(IList<IList<XYZ>>, ElementId) | — | `public TessellatedFace ( IList < IList < XYZ >> allLoopVertices , ElementId materialId )` |
| Constructor | TessellatedFace(IList<XYZ>, ElementId) | — | `public TessellatedFace ( IList < XYZ > outerLoopVertices , ElementId materialId )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetBoundaryLoops | — | `public IList < IList < XYZ >> GetBoundaryLoops ()` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | MaterialId | — | `public ElementId MaterialId { get ; set ; }` |