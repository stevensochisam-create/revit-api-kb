---
type: FabricSheet
namespace: Autodesk.Revit.DB.Structure
version: 2026
members: 38
tags: [revit-api, class]
---

# FabricSheet

`Autodesk.Revit.DB.Structure.FabricSheet` · Revit 2026 · 38 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Create | — | `` |
| Method | Create(Document, Element, ElementId) | — | `public static FabricSheet Create ( Document document , Element hostElement , ElementId fabricSheetTypeId )` |
| Method | Create(Document, ElementId, ElementId, CurveLoop) | — | `public static FabricSheet Create ( Document document , ElementId concreteHostElementId , ElementId fabricSheetTypeId , CurveLoop bendProfile )` |
| Method | GetBendProfile | — | `public CurveLoop GetBendProfile ()` |
| Method | GetBendProfileWithFillets | — | `public CurveLoop GetBendProfileWithFillets ()` |
| Method | GetReinforcementRoundingManager | — | `public FabricRoundingManager GetReinforcementRoundingManager ()` |
| Method | GetSegmentParameterIdsAndLengths | — | `public IDictionary < ElementId , double > GetSegmentParameterIdsAndLengths ( bool rounded )` |
| Method | GetSheetLocation | — | `public Transform GetSheetLocation ()` |
| Method | GetWireCenterlines | — | `` |
| Method | GetWireCenterlines | — | `public IList < Curve > GetWireCenterlines ()` |
| Method | GetWireCenterlines(WireDistributionDirection) | — | `public IList < Curve > GetWireCenterlines ( WireDistributionDirection wireDirection )` |
| Method | IsCoverOffsetValid | — | `public bool IsCoverOffsetValid ( double coverOffset )` |
| Method | IsNotBent | — | `public bool IsNotBent ()` |
| Method | IsSingleFabricSheetWithinHost | — | `public bool IsSingleFabricSheetWithinHost ( Element hostElement , Transform transform )` |
| Method | IsUnobscuredInView | — | `public bool IsUnobscuredInView ( View view )` |
| Method | IsValidHost | — | `` |
| Method | IsValidHost(Document, ElementId) | — | `public static bool IsValidHost ( Document document , ElementId concreteHostElementId )` |
| Method | IsValidHost(Element) | — | `public static bool IsValidHost ( Element host )` |
| Method | PlaceInHost | — | `public void PlaceInHost ( Element hostElement , Transform transform )` |
| Method | SetBendProfile | — | `public void SetBendProfile ( CurveLoop bendProfile )` |
| Method | SetSegmentLength | — | `public void SetSegmentLength ( ElementId segmentParameterId , double value )` |
| Method | SetUnobscuredInView | — | `public void SetUnobscuredInView ( View view , bool unobscured )` |
| Property | BendFinalLoopOrientationVector | — | `public XYZ BendFinalLoopOrientationVector { get ; }` |
| Property | BentFabricBendDirection | — | `public BentFabricBendDirection BentFabricBendDirection { get ; set ; }` |
| Property | BentFabricLongitudinalCutLength | — | `public double BentFabricLongitudinalCutLength { get ; set ; }` |
| Property | BentFabricStraightWiresLocation | — | `public BentFabricStraightWiresLocation BentFabricStraightWiresLocation { get ; set ; }` |
| Property | CoverOffset | — | `public double CoverOffset { get ; set ; }` |
| Property | CutOverallLength | — | `public double CutOverallLength { get ; }` |
| Property | CutOverallWidth | — | `public double CutOverallWidth { get ; }` |
| Property | CutSheetMass | — | `public double CutSheetMass { get ; }` |
| Property | DistributionOfWiresAtCover | — | `public WireDistributionDirection DistributionOfWiresAtCover { get ; set ; }` |
| Property | FabricAreaOwnerId | — | `public ElementId FabricAreaOwnerId { get ; }` |
| Property | FabricHostReference | — | `public FabricHostReference FabricHostReference { get ; set ; }` |
| Property | FabricLocation | — | `public FabricLocation FabricLocation { get ; set ; }` |
| Property | FabricNumber | — | `public string FabricNumber { get ; }` |
| Property | HostId | — | `public ElementId HostId { get ; }` |
| Property | IsBent | — | `public bool IsBent { get ; }` |
| Property | SketchId | — | `public ElementId SketchId { get ; }` |