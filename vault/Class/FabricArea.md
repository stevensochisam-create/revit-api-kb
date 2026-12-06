---
type: FabricArea
namespace: Autodesk.Revit.DB.Structure
version: 2026
members: 28
tags: [revit-api, class]
---

# FabricArea

`Autodesk.Revit.DB.Structure.FabricArea` · Revit 2026 · 28 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CopyCurveLoopsInSketch | — | `public IList < CurveLoop > CopyCurveLoopsInSketch ()` |
| Method | Create | — | `` |
| Method | Create(Document, Element, IList<CurveLoop>, XYZ, XYZ, ElementId, ElementId) | — | `public static FabricArea Create ( Document aDoc , Element hostElement , IList < CurveLoop > curveLoops , XYZ majorDirection , XYZ majorDirectionOrigin , ElementId fabricAreaTypeId , ElementId fabricSheetTypeId )` |
| Method | Create(Document, Element, XYZ, ElementId, ElementId) | — | `public static FabricArea Create ( Document aDoc , Element hostElement , XYZ majorDirection , ElementId fabricAreaTypeId , ElementId fabricSheetTypeId )` |
| Method | GetBoundaryCurveIds | — | `public IList < ElementId > GetBoundaryCurveIds ()` |
| Method | GetFabricSheetElementIds | — | `public IList < ElementId > GetFabricSheetElementIds ()` |
| Method | GetReinforcementRoundingManager | — | `public FabricRoundingManager GetReinforcementRoundingManager ()` |
| Method | GetTotalSheetMass | — | `public double GetTotalSheetMass ()` |
| Method | GetValidViewsForTags | — | `public IList < ElementId > GetValidViewsForTags ()` |
| Method | IsCoverOffsetValid | — | `public bool IsCoverOffsetValid ( double coverOffset )` |
| Method | IsValidMajorLapSplice | — | `public bool IsValidMajorLapSplice ( double majorLapSplice )` |
| Method | IsValidMinorLapSplice | — | `public bool IsValidMinorLapSplice ( double minorLapSplice )` |
| Method | RemoveFabricReinforcementSystem | — | `public static IList < ElementId > RemoveFabricReinforcementSystem ( Document doc , FabricArea system )` |
| Property | CoverOffset | — | `public double CoverOffset { get ; set ; }` |
| Property | Direction | — | `public XYZ Direction { get ; }` |
| Property | DirectionOrigin | — | `public XYZ DirectionOrigin { get ; }` |
| Property | DistributionOfWiresAtCover | — | `public WireDistributionDirection DistributionOfWiresAtCover { get ; set ; }` |
| Property | FabricAreaType | — | `public FabricAreaType FabricAreaType { get ; }` |
| Property | FabricLocation | — | `public FabricLocation FabricLocation { get ; set ; }` |
| Property | FabricSheetTypeId | — | `public ElementId FabricSheetTypeId { get ; set ; }` |
| Property | HostId | — | `public ElementId HostId { get ; }` |
| Property | LapSplicePosition | — | `public FabricLapSplicePosition LapSplicePosition { get ; set ; }` |
| Property | MajorLapSpliceLength | — | `public double MajorLapSpliceLength { get ; set ; }` |
| Property | MajorSheetAlignment | — | `public FabricSheetAlignment MajorSheetAlignment { get ; set ; }` |
| Property | MinorLapSpliceLength | — | `public double MinorLapSpliceLength { get ; set ; }` |
| Property | MinorSheetAlignment | — | `public FabricSheetAlignment MinorSheetAlignment { get ; set ; }` |
| Property | SketchId | — | `public ElementId SketchId { get ; }` |
| Property | TagViewId | — | `public ElementId TagViewId { get ; set ; }` |