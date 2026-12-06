---
type: StairsLanding
namespace: Autodesk.Revit.DB.Architecture
version: 2026
members: 13
tags: [revit-api, class]
---

# StairsLanding

`Autodesk.Revit.DB.Architecture.StairsLanding` · Revit 2026 · 13 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CanCreateAutomaticLanding | — | `public static bool CanCreateAutomaticLanding ( Document document , ElementId firstRunId , ElementId secondRunId )` |
| Method | CreateAutomaticLanding | — | `public static IList < ElementId > CreateAutomaticLanding ( Document document , ElementId firstRunId , ElementId secondRunId )` |
| Method | CreateSketchedLanding | — | `public static StairsLanding CreateSketchedLanding ( Document document , ElementId stairsId , CurveLoop curveLoop , double baseElevation )` |
| Method | CreateSketchedLandingWithSlopeData | — | `public static StairsLanding CreateSketchedLandingWithSlopeData ( Document document , ElementId stairsId , IList < SketchedStairsCurveData > curveLoop , double baseElevation )` |
| Method | GetAllSupports | — | `public IList < ElementId > GetAllSupports ()` |
| Method | GetConnections | — | `public IList < StairsComponentConnection > GetConnections ()` |
| Method | GetFootprintBoundary | — | `public CurveLoop GetFootprintBoundary ()` |
| Method | GetStairs | — | `public Stairs GetStairs ()` |
| Method | GetStairsPath | — | `public CurveLoop GetStairsPath ()` |
| Method | SetSketchedLandingBoundaryAndPath | — | `public void SetSketchedLandingBoundaryAndPath ( Document document , CurveLoop boundaryCurveLoop , CurveLoop pathCurveLoop )` |
| Property | BaseElevation | — | `public double BaseElevation { get ; set ; }` |
| Property | IsAutomaticLanding | — | `public bool IsAutomaticLanding { get ; }` |
| Property | Thickness | — | `public double Thickness { get ; }` |