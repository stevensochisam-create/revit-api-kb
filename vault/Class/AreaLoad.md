---
type: AreaLoad
namespace: Autodesk.Revit.DB.Structure
version: 2026
members: 16
tags: [revit-api, class]
---

# AreaLoad

`Autodesk.Revit.DB.Structure.AreaLoad` · Revit 2026 · 16 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AreCurveLoopsValid | — | `public static bool AreCurveLoopsValid ( IList < CurveLoop > loops )` |
| Method | Create | — | `` |
| Method | Create(Document, ElementId, IList<CurveLoop>, IList<XYZ>, IList<Int32>, IList<Int32>, AreaLoadType) | — | `public static AreaLoad Create ( Document document , ElementId hostElemId , IList < CurveLoop > loops , IList < XYZ > forceVectors , IList < int > refPointCurveIndexes , IList < int > refPointCurveEnds , AreaLoadType symb` |
| Method | Create(Document, ElementId, IList<CurveLoop>, XYZ, AreaLoadType) | — | `public static AreaLoad Create ( Document document , ElementId hostElemId , IList < CurveLoop > loops , XYZ forceVector , AreaLoadType symbol )` |
| Method | Create(Document, ElementId, XYZ, AreaLoadType) | — | `public static AreaLoad Create ( Document document , ElementId hostElemId , XYZ forceVector , AreaLoadType symbol )` |
| Method | GetLoops | — | `public IList < CurveLoop > GetLoops ()` |
| Method | GetRefPoint | — | `public XYZ GetRefPoint ( int index )` |
| Method | IsCurveLoopsInsideHostBoundaries | — | `public static bool IsCurveLoopsInsideHostBoundaries ( Document doc , ElementId hostId , IList < CurveLoop > loops )` |
| Method | IsValidHostId | — | `public static bool IsValidHostId ( Document pDoc , ElementId hostId )` |
| Method | SetLoops | — | `public bool SetLoops ( Document doc , IList < CurveLoop > newLoops )` |
| Property | Area | — | `public double Area { get ; }` |
| Property | ForceVector1 | — | `public XYZ ForceVector1 { get ; set ; }` |
| Property | ForceVector2 | — | `public XYZ ForceVector2 { get ; set ; }` |
| Property | ForceVector3 | — | `public XYZ ForceVector3 { get ; set ; }` |
| Property | IsProjected | — | `public bool IsProjected { get ; set ; }` |
| Property | NumRefPoints | — | `public int NumRefPoints { get ; }` |