---
type: RebarSpliceUtils
namespace: Autodesk.Revit.DB.Structure
version: 2026
members: 12
tags: [revit-api, class]
---

# RebarSpliceUtils

`Autodesk.Revit.DB.Structure.RebarSpliceUtils` · Revit 2026 · 12 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CanRebarBeSpliced | — | `` |
| Method | CanRebarBeSpliced(Rebar, RebarSpliceOptions, Line, ElementId) | — | `public static RebarSpliceError CanRebarBeSpliced ( Rebar rebar , RebarSpliceOptions spliceOptions , Line line , ElementId viewId )` |
| Method | CanRebarBeSpliced(Rebar, RebarSpliceOptions, Line, XYZ) | — | `public static RebarSpliceError CanRebarBeSpliced ( Rebar rebar , RebarSpliceOptions spliceOptions , Line line , XYZ linePlaneNormal )` |
| Method | CanRebarBeSpliced(Rebar, RebarSpliceOptions, RebarSpliceGeometry) | — | `public static RebarSpliceError CanRebarBeSpliced ( Rebar rebar , RebarSpliceOptions spliceOptions , RebarSpliceGeometry spliceGeometry )` |
| Method | GetLapDirectionForSpliceGeometryAndPosition | — | `public static XYZ GetLapDirectionForSpliceGeometryAndPosition ( Rebar rebar , RebarSpliceGeometry spliceGeometry , RebarSplicePosition splicePosition )` |
| Method | GetSpliceChain | — | `public static IList < ElementId > GetSpliceChain ( Rebar rebar )` |
| Method | GetSpliceGeometries | — | `public static RebarSpliceByRulesResult GetSpliceGeometries ( Document document , ElementId rebarIdToSplit , RebarSpliceOptions spliceOptions , RebarSpliceRules spliceRules )` |
| Method | SpliceRebar | — | `` |
| Method | SpliceRebar(Document, ElementId, RebarSpliceOptions, IList<RebarSpliceGeometry>) | — | `public static IList < ElementId > SpliceRebar ( Document document , ElementId rebarIdToSplit , RebarSpliceOptions spliceOptions , IList < RebarSpliceGeometry > spliceGeometries )` |
| Method | SpliceRebar(Document, ElementId, RebarSpliceOptions, Line, ElementId) | — | `public static IList < ElementId > SpliceRebar ( Document document , ElementId rebarIdToSplit , RebarSpliceOptions spliceOptions , Line line , ElementId viewId )` |
| Method | SpliceRebar(Document, ElementId, RebarSpliceOptions, Line, XYZ) | — | `public static IList < ElementId > SpliceRebar ( Document document , ElementId rebarIdToSplit , RebarSpliceOptions spliceOptions , Line line , XYZ linePlaneNormal )` |
| Method | UnifyRebarsIntoOne | — | `public static ElementId UnifyRebarsIntoOne ( Document document , ElementId firstRebarId , ElementId secondRebarId )` |