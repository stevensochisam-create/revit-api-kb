---
type: Toposolid
namespace: Autodesk.Revit.DB
version: 2026
members: 22
tags: [revit-api, class]
---

# Toposolid

`Autodesk.Revit.DB.Toposolid` · Revit 2026 · 22 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CanBeExcavatedBy | — | `public bool CanBeExcavatedBy ( ElementId elementId )` |
| Method | Create | — | `` |
| Method | Create(Document, IList<CurveLoop>, ElementId, ElementId) | — | `public static Toposolid Create ( Document document , IList < CurveLoop > profiles , ElementId topoTypeId , ElementId levelId )` |
| Method | Create(Document, IList<CurveLoop>, IList<XYZ>, ElementId, ElementId) | — | `public static Toposolid Create ( Document document , IList < CurveLoop > profiles , IList < XYZ > points , ElementId topoTypeId , ElementId levelId )` |
| Method | Create(Document, IList<XYZ>, ElementId, ElementId) | — | `public static Toposolid Create ( Document document , IList < XYZ > points , ElementId topoTypeId , ElementId levelId )` |
| Method | CreateFromTopographySurface | — | `public static Toposolid CreateFromTopographySurface ( Document document , ElementId hostSurfaceId , ElementId topoTypeId , ElementId levelId )` |
| Method | CreateSubDivision | — | `` |
| Method | CreateSubDivision(Document, ElementId, IList<CurveLoop>) | — | `public Toposolid CreateSubDivision ( Document document , ElementId topoTypeId , IList < CurveLoop > profiles )` |
| Method | CreateSubDivision(Document, IList<CurveLoop>) | — | `public Toposolid CreateSubDivision ( Document document , IList < CurveLoop > profiles )` |
| Method | ExcavateBy | — | `public void ExcavateBy ( ElementId elementId )` |
| Method | GetIntersectingElementData | — | `public IList < IntersectingElementData > GetIntersectingElementData ()` |
| Method | GetSlabShapeEditor | — | `public SlabShapeEditor GetSlabShapeEditor ()` |
| Method | GetSubDivisionIds | — | `public IList < ElementId > GetSubDivisionIds ()` |
| Method | IsCutVoidStabilityEnabled | — | `public static bool IsCutVoidStabilityEnabled ( Document document )` |
| Method | IsSmoothedSurfaceEnabled | — | `public static bool IsSmoothedSurfaceEnabled ( Document document )` |
| Method | RemoveExcavationBy | — | `public void RemoveExcavationBy ( ElementId elementId )` |
| Method | SetCutVoidStability | — | `public static void SetCutVoidStability ( Document document , bool enable )` |
| Method | SetSmoothedSurface | — | `public static void SetSmoothedSurface ( Document document , bool enable )` |
| Method | Simplify | — | `public void Simplify ( double percentage )` |
| Method | Split | — | `public IList < ElementId > Split ( IList < CurveLoop > splitCurveLoops )` |
| Property | HostTopoId | — | `public ElementId HostTopoId { get ; }` |
| Property | SketchId | — | `public ElementId SketchId { get ; }` |