---
type: Ceiling
namespace: Autodesk.Revit.DB
version: 2026
members: 5
tags: [revit-api, class]
---

# Ceiling

`Autodesk.Revit.DB.Ceiling` · Revit 2026 · 5 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Create | — | `` |
| Method | Create(Document, IList<CurveLoop>, ElementId, ElementId) | — | `public static Ceiling Create ( Document document , IList < CurveLoop > curveLoops , ElementId ceilingTypeId , ElementId levelId )` |
| Method | Create(Document, IList<CurveLoop>, ElementId, ElementId, Line, Double) | — | `public static Ceiling Create ( Document document , IList < CurveLoop > curveLoops , ElementId ceilingTypeId , ElementId levelId , Line slopeArrow , double slope )` |
| Method | GetCeilingGridLines | — | `public IList < Curve > GetCeilingGridLines ( bool includeBoundary )` |
| Property | SketchId | — | `public ElementId SketchId { get ; }` |