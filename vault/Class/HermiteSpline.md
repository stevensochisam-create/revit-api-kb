---
type: HermiteSpline
namespace: Autodesk.Revit.DB
version: 2026
members: 7
tags: [revit-api, class]
---

# HermiteSpline

`Autodesk.Revit.DB.HermiteSpline` · Revit 2026 · 7 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Create | — | `` |
| Method | Create(IList<XYZ>, Boolean) | — | `public static HermiteSpline Create ( IList < XYZ > controlPoints , bool periodic )` |
| Method | Create(IList<XYZ>, Boolean, HermiteSplineTangents) | — | `public static HermiteSpline Create ( IList < XYZ > controlPoints , bool periodic , HermiteSplineTangents tangents )` |
| Property | ControlPoints | — | `public IList < XYZ > ControlPoints { get ; set ; }` |
| Property | IsPeriodic | — | `public bool IsPeriodic { get ; }` |
| Property | Parameters | — | `public DoubleArray Parameters { get ; }` |
| Property | Tangents | — | `public IList < XYZ > Tangents { get ; }` |