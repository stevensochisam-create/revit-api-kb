---
type: PathOfTravel
namespace: Autodesk.Revit.DB.Analysis
version: 2026
members: 27
tags: [revit-api, class]
---

# PathOfTravel

`Autodesk.Revit.DB.Analysis.PathOfTravel` · Revit 2026 · 27 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Create | — | `` |
| Method | Create(View, XYZ, XYZ) | — | `public static PathOfTravel Create ( View DBView , XYZ pathStart , XYZ pathEnd )` |
| Method | Create(View, XYZ, XYZ, PathOfTravelCalculationStatus) | — | `public static PathOfTravel Create ( View DBView , XYZ pathStart , XYZ pathEnd , out PathOfTravelCalculationStatus resultStatus )` |
| Method | CreateMapped | — | `` |
| Method | CreateMapped(View, IList<XYZ>, IList<XYZ>) | — | `public static IList < PathOfTravel > CreateMapped ( View DBView , IList < XYZ > pathStarts , IList < XYZ > pathEnds )` |
| Method | CreateMapped(View, IList<XYZ>, IList<XYZ>, IList<PathOfTravelCalculationStatus>) | — | `public static IList < PathOfTravel > CreateMapped ( View DBView , IList < XYZ > pathStarts , IList < XYZ > pathEnds , out IList < PathOfTravelCalculationStatus > resultStatus )` |
| Method | CreateMultiple | — | `` |
| Method | CreateMultiple(View, IList<XYZ>, IList<XYZ>) | — | `public static IList < PathOfTravel > CreateMultiple ( View DBView , IList < XYZ > pathStarts , IList < XYZ > pathEnds )` |
| Method | CreateMultiple(View, IList<XYZ>, IList<XYZ>, IList<PathOfTravelCalculationStatus>) | — | `public static IList < PathOfTravel > CreateMultiple ( View DBView , IList < XYZ > pathStarts , IList < XYZ > pathEnds , out IList < PathOfTravelCalculationStatus > resultStatus )` |
| Method | FindEndsOfShortestPaths | — | `public static IList < XYZ > FindEndsOfShortestPaths ( View DBView , IList < XYZ > destinationPoints , IList < XYZ > startPoints )` |
| Method | FindShortestPaths | — | `public static IList < IList < XYZ >> FindShortestPaths ( View DBView , IList < XYZ > destinationPoints , IList < XYZ > startPoints )` |
| Method | FindStartsOfLongestPathsFromRooms | — | `public static IList < XYZ > FindStartsOfLongestPathsFromRooms ( View DBView , IList < XYZ > destinationPoints )` |
| Method | GetCurves | — | `public IList < Curve > GetCurves ()` |
| Method | GetWaypoints | — | `public IList < XYZ > GetWaypoints ()` |
| Method | InsertWaypoint | — | `public void InsertWaypoint ( XYZ waypoint , int index )` |
| Method | IsInRevealObstaclesMode | — | `public static bool IsInRevealObstaclesMode ( View DBView )` |
| Method | RemoveWaypoint | — | `public void RemoveWaypoint ( int index )` |
| Method | SetRevealObstaclesMode | — | `public static PathOfTravelCalculationStatus SetRevealObstaclesMode ( View DBView , bool newState )` |
| Method | SetWaypoint | — | `public void SetWaypoint ( XYZ waypoint , int index )` |
| Method | Update | — | `public PathOfTravelCalculationStatus Update ()` |
| Method | UpdateMultiple | — | `` |
| Method | UpdateMultiple(Document, IList<ElementId>) | — | `public static int UpdateMultiple ( Document adoc , IList < ElementId > elementsToUpdate )` |
| Method | UpdateMultiple(Document, IList<ElementId>, IList<PathOfTravelCalculationStatus>) | — | `public static int UpdateMultiple ( Document adoc , IList < ElementId > elementsToUpdate , out IList < PathOfTravelCalculationStatus > resultStatus )` |
| Property | LineStyle | — | `public ElementId LineStyle { get ; set ; }` |
| Property | PathEnd | — | `public XYZ PathEnd { get ; set ; }` |
| Property | PathMidpoint | — | `public XYZ PathMidpoint { get ; }` |
| Property | PathStart | — | `public XYZ PathStart { get ; set ; }` |