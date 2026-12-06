---
type: DividedPath
namespace: Autodesk.Revit.DB
version: 2026
members: 34
tags: [revit-api, class]
---

# DividedPath

`Autodesk.Revit.DB.DividedPath` · Revit 2026 · 34 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AreCurveReferencesConnected | — | `public static bool AreCurveReferencesConnected ( Document document , IList < Reference > curveReferences )` |
| Method | Create | — | `` |
| Method | Create(Document, IList<Reference>) | — | `public static DividedPath Create ( Document document , IList < Reference > curveReferences )` |
| Method | Create(Document, IList<Reference>, ICollection<ElementId>) | — | `public static DividedPath Create ( Document document , IList < Reference > curveReferences , ICollection < ElementId > intersectors )` |
| Method | Flip | — | `public void Flip ()` |
| Method | GetIntersectingElements | — | `public ICollection < ElementId > GetIntersectingElements ()` |
| Method | IsCurveReferenceValid | — | `public static bool IsCurveReferenceValid ( Document document , Reference curveReference )` |
| Method | IsIntersectorValidForCreation | — | `public static bool IsIntersectorValidForCreation ( Document document , ElementId intersector )` |
| Method | IsIntersectorValidForDividedPath | — | `public bool IsIntersectorValidForDividedPath ( ElementId intersector )` |
| Method | IsValidBeginningIndent | — | `public bool IsValidBeginningIndent ( double beginningIndent )` |
| Method | IsValidEndIndent | — | `public bool IsValidEndIndent ( double endIndent )` |
| Method | IsValidFixedNumberOfPoints | — | `public static bool IsValidFixedNumberOfPoints ( int fixedNumberOfPoints )` |
| Method | IsValidMeasurementType | — | `public bool IsValidMeasurementType ( DividedPathMeasurementType measurementType )` |
| Method | IsValidSpacingRuleJustification | — | `public bool IsValidSpacingRuleJustification ( SpacingRuleJustification justification )` |
| Method | IsValidSpacingRuleLayout | — | `public bool IsValidSpacingRuleLayout ( SpacingRuleLayout layout )` |
| Method | SeparateReferencesIntoConnectedReferences | — | `public static IList < IList < Reference >> SeparateReferencesIntoConnectedReferences ( Document document , IList < Reference > curveReferences )` |
| Method | SetIntersectingElements | — | `public void SetIntersectingElements ( ICollection < ElementId > intersectors )` |
| Property | BeginningIndent | — | `public double BeginningIndent { get ; set ; }` |
| Property | DisplayNodeNumbers | — | `public bool DisplayNodeNumbers { get ; set ; }` |
| Property | DisplayNodes | — | `public bool DisplayNodes { get ; set ; }` |
| Property | DisplayReferenceCurves | — | `public bool DisplayReferenceCurves { get ; set ; }` |
| Property | Distance | — | `public double Distance { get ; set ; }` |
| Property | EndIndent | — | `public double EndIndent { get ; set ; }` |
| Property | FixedNumberOfPoints | — | `public int FixedNumberOfPoints { get ; set ; }` |
| Property | Flipped | — | `public bool Flipped { get ; }` |
| Property | IsClosedLoop | — | `public bool IsClosedLoop { get ; }` |
| Property | IsCyclical | — | `public bool IsCyclical { get ; }` |
| Property | MaximumDistance | — | `public double MaximumDistance { get ; set ; }` |
| Property | MeasurementType | — | `public DividedPathMeasurementType MeasurementType { get ; set ; }` |
| Property | MinimumDistance | — | `public double MinimumDistance { get ; set ; }` |
| Property | NumberOfPoints | — | `public int NumberOfPoints { get ; }` |
| Property | SpacingRuleJustification | — | `public SpacingRuleJustification SpacingRuleJustification { get ; set ; }` |
| Property | SpacingRuleLayout | — | `public SpacingRuleLayout SpacingRuleLayout { get ; set ; }` |
| Property | TotalPathLength | — | `public double TotalPathLength { get ; }` |