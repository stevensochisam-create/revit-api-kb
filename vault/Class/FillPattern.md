---
type: FillPattern
namespace: Autodesk.Revit.DB
version: 2026
members: 23
tags: [revit-api, class]
---

# FillPattern

`Autodesk.Revit.DB.FillPattern` · Revit 2026 · 23 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | FillPattern | — | `` |
| Constructor | FillPattern | — | `public FillPattern ()` |
| Constructor | FillPattern(FillPattern) | — | `public FillPattern ( FillPattern other )` |
| Constructor | FillPattern(String, FillPatternTarget, FillPatternHostOrientation) | — | `public FillPattern ( string name , FillPatternTarget target , FillPatternHostOrientation orientation )` |
| Constructor | FillPattern(String, FillPatternTarget, FillPatternHostOrientation, Double, Double) | — | `public FillPattern ( string name , FillPatternTarget target , FillPatternHostOrientation orientation , double angle , double spacing1 )` |
| Constructor | FillPattern(String, FillPatternTarget, FillPatternHostOrientation, Double, Double, Double) | — | `public FillPattern ( string name , FillPatternTarget target , FillPatternHostOrientation orientation , double angle , double spacing1 , double spacing2 )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | ExpandDots | — | `public bool ExpandDots ()` |
| Method | ExportToPAT | — | `public static bool ExportToPAT ( IList < FillPattern > fillPatterns , string filename )` |
| Method | GetFillGrid | — | `public FillGrid GetFillGrid ( int gridIdx )` |
| Method | GetFillGrids | — | `public IList < FillGrid > GetFillGrids ()` |
| Method | IsEqual | — | `public bool IsEqual ( FillPattern other )` |
| Method | SetFillGrid | — | `public void SetFillGrid ( int gridIdx , FillGrid fillGrid )` |
| Method | SetFillGrids | — | `public void SetFillGrids ( IList < FillGrid > fillGrids )` |
| Property | GridCount | — | `public int GridCount { get ; }` |
| Property | HostOrientation | — | `public FillPatternHostOrientation HostOrientation { get ; set ; }` |
| Property | IsSolidFill | — | `public bool IsSolidFill { get ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | LengthPerArea | — | `public double LengthPerArea { get ; }` |
| Property | LinesPerLength | — | `public double LinesPerLength { get ; }` |
| Property | Name | — | `public string Name { get ; set ; }` |
| Property | StrokesPerArea | — | `public double StrokesPerArea { get ; }` |
| Property | Target | — | `public FillPatternTarget Target { get ; set ; }` |