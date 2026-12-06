---
type: StairsRun
namespace: Autodesk.Revit.DB.Architecture
version: 2026
members: 26
tags: [revit-api, class]
---

# StairsRun

`Autodesk.Revit.DB.Architecture.StairsRun` · Revit 2026 · 26 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CreateSketchedRun | — | `public static StairsRun CreateSketchedRun ( Document document , ElementId stairsId , double baseElevation , IList < Curve > boundaryCurves , IList < Curve > riserCurves , IList < Curve > stairsPath )` |
| Method | CreateSketchedRunWithSlopeData | — | `public static StairsRun CreateSketchedRunWithSlopeData ( Document document , ElementId stairsId , double baseElevation , IList < SketchedStairsCurveData > boundaryCurves , IList < Curve > riserCurves , IList < Curve > st` |
| Method | CreateSpiralRun | — | `public static StairsRun CreateSpiralRun ( Document document , ElementId stairsId , XYZ center , double radius , double startAngle , double includedAngle , bool clockwise , StairsRunJustification justification )` |
| Method | CreateStraightRun | — | `public static StairsRun CreateStraightRun ( Document document , ElementId stairsId , Line locationPath , StairsRunJustification justification )` |
| Method | GetAllSupports | — | `public IList < ElementId > GetAllSupports ()` |
| Method | GetConnections | — | `public IList < StairsComponentConnection > GetConnections ()` |
| Method | GetFootprintBoundary | — | `public CurveLoop GetFootprintBoundary ()` |
| Method | GetLeftSupports | — | `public IList < ElementId > GetLeftSupports ()` |
| Method | GetNumberSystemReference | — | `public Reference GetNumberSystemReference ( StairsNumberSystemReferenceOption referenceOption )` |
| Method | GetRightSupports | — | `public IList < ElementId > GetRightSupports ()` |
| Method | GetStairs | — | `public Stairs GetStairs ()` |
| Method | GetStairsPath | — | `public CurveLoop GetStairsPath ()` |
| Method | SetLocationPathForSpiralRun | — | `public static bool SetLocationPathForSpiralRun ( StairsRun stairsRun , XYZ center , double radius , double startAngle , double includedAngle , bool clockwise , StairsRunJustification justification )` |
| Method | SetLocationPathForStraightRun | — | `public static bool SetLocationPathForStraightRun ( StairsRun stairsRun , Line locationPath )` |
| Property | ActualRisersNumber | — | `public int ActualRisersNumber { get ; }` |
| Property | ActualRunWidth | — | `public double ActualRunWidth { get ; set ; }` |
| Property | ActualTreadsNumber | — | `public int ActualTreadsNumber { get ; }` |
| Property | BaseElevation | — | `public double BaseElevation { get ; set ; }` |
| Property | BeginsWithRiser | — | `public bool BeginsWithRiser { get ; set ; }` |
| Property | EndsWithRiser | — | `public bool EndsWithRiser { get ; set ; }` |
| Property | ExtensionBelowRiserBase | — | `public double ExtensionBelowRiserBase { get ; set ; }` |
| Property | ExtensionBelowTreadBase | — | `public double ExtensionBelowTreadBase { get ; set ; }` |
| Property | Height | — | `public double Height { get ; }` |
| Property | LocationLineJustification | — | `public StairsRunJustification LocationLineJustification { get ; set ; }` |
| Property | StairsRunStyle | — | `public StairsRunStyle StairsRunStyle { get ; }` |
| Property | TopElevation | — | `public double TopElevation { get ; set ; }` |