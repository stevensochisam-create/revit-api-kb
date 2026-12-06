---
type: FillGrid
namespace: Autodesk.Revit.DB
version: 2026
members: 21
tags: [revit-api, class]
---

# FillGrid

`Autodesk.Revit.DB.FillGrid` · Revit 2026 · 21 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | FillGrid | — | `` |
| Constructor | FillGrid | — | `public FillGrid ()` |
| Constructor | FillGrid(Double, Double) | — | `public FillGrid ( double angle , double offset )` |
| Constructor | FillGrid(FillGrid) | — | `public FillGrid ( FillGrid other )` |
| Method | CalculateLengthPerArea | — | `public double CalculateLengthPerArea ()` |
| Method | CalculateLinesPerLength | — | `public double CalculateLinesPerLength ()` |
| Method | CalculateStrokesPerArea | — | `public double CalculateStrokesPerArea ()` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetHatchingDirection | — | `public UV GetHatchingDirection ()` |
| Method | GetPointLineZone | — | `` |
| Method | GetPointLineZone(UV) | — | `public int GetPointLineZone ( UV point )` |
| Method | GetPointLineZone(UV, UV) | — | `public int GetPointLineZone ( UV point , out UV nearestPoint )` |
| Method | GetSegmentDirection | — | `public UV GetSegmentDirection ()` |
| Method | GetSegments | — | `public IList < double > GetSegments ()` |
| Method | IsEqual | — | `public bool IsEqual ( FillGrid other )` |
| Method | SetSegments | — | `public void SetSegments ( IList < double > segArr )` |
| Property | Angle | — | `public double Angle { get ; set ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | Offset | — | `public double Offset { get ; set ; }` |
| Property | Origin | — | `public UV Origin { get ; set ; }` |
| Property | Shift | — | `public double Shift { get ; set ; }` |