---
type: FabricSheetType
namespace: Autodesk.Revit.DB.Structure
version: 2026
members: 36
tags: [revit-api, class]
---

# FabricSheetType

`Autodesk.Revit.DB.Structure.FabricSheetType` · Revit 2026 · 36 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CreateDefaultFabricSheetType | — | `public static ElementId CreateDefaultFabricSheetType ( Document ADoc )` |
| Method | GetReinforcementRoundingManager | — | `public FabricRoundingManager GetReinforcementRoundingManager ()` |
| Method | GetWireItem | — | `public FabricWireItem GetWireItem ( int wireIndex , WireDistributionDirection direction )` |
| Method | IsCustom | — | `public bool IsCustom ()` |
| Method | IsValidMajorLapSplice | — | `public bool IsValidMajorLapSplice ( double majorLapSplice )` |
| Method | IsValidMinorLapSplice | — | `public bool IsValidMinorLapSplice ( double minorLapSplice )` |
| Method | SetLayoutAsCustomPattern | — | `public void SetLayoutAsCustomPattern ( double minorStartOverhang , double majorStartOverhang , IList < FabricWireItem > minorFabricWireItems , IList < FabricWireItem > majorFabricWireItems )` |
| Method | SetMajorLayoutAsActualSpacing | — | `public void SetMajorLayoutAsActualSpacing ( double overallWidth , double minorStartOverhang , double spacing )` |
| Method | SetMajorLayoutAsFixedNumber | — | `public void SetMajorLayoutAsFixedNumber ( double overallWidth , double minorStartOverhang , double minorEndOverhang , int numberOfWires )` |
| Method | SetMajorLayoutAsMaximumSpacing | — | `public void SetMajorLayoutAsMaximumSpacing ( double overallWidth , double minorStartOverhang , double minorEndOverhang , double spacing )` |
| Method | SetMajorLayoutAsNumberWithSpacing | — | `public void SetMajorLayoutAsNumberWithSpacing ( double overallWidth , double minorStartOverhang , int numberOfWires , double spacing )` |
| Method | SetMinorLayoutAsActualSpacing | — | `public void SetMinorLayoutAsActualSpacing ( double overallLength , double majorStartOverhang , double spacing )` |
| Method | SetMinorLayoutAsFixedNumber | — | `public void SetMinorLayoutAsFixedNumber ( double overallLength , double majorStartOverhang , double majorEndOverhang , int numberOfWires )` |
| Method | SetMinorLayoutAsMaximumSpacing | — | `public void SetMinorLayoutAsMaximumSpacing ( double overallLength , double majorStartOverhang , double majorEndOverhang , double spacing )` |
| Method | SetMinorLayoutAsNumberWithSpacing | — | `public void SetMinorLayoutAsNumberWithSpacing ( double overallLength , double majorStartOverhang , int numberOfWires , double spacing )` |
| Property | MajorDirectionWireType | — | `public ElementId MajorDirectionWireType { get ; set ; }` |
| Property | MajorEndOverhang | — | `public double MajorEndOverhang { get ; }` |
| Property | MajorLapSpliceLength | — | `public double MajorLapSpliceLength { get ; set ; }` |
| Property | MajorLayoutPattern | — | `public FabricSheetLayoutPattern MajorLayoutPattern { get ; }` |
| Property | MajorNumberOfWires | — | `public int MajorNumberOfWires { get ; }` |
| Property | MajorReinforcementArea | — | `public double MajorReinforcementArea { get ; }` |
| Property | MajorSpacing | — | `public double MajorSpacing { get ; }` |
| Property | MajorStartOverhang | — | `public double MajorStartOverhang { get ; }` |
| Property | Material | — | `public ElementId Material { get ; set ; }` |
| Property | MinorDirectionWireType | — | `public ElementId MinorDirectionWireType { get ; set ; }` |
| Property | MinorEndOverhang | — | `public double MinorEndOverhang { get ; }` |
| Property | MinorLapSpliceLength | — | `public double MinorLapSpliceLength { get ; set ; }` |
| Property | MinorLayoutPattern | — | `public FabricSheetLayoutPattern MinorLayoutPattern { get ; }` |
| Property | MinorNumberOfWires | — | `public int MinorNumberOfWires { get ; }` |
| Property | MinorReinforcementArea | — | `public double MinorReinforcementArea { get ; }` |
| Property | MinorSpacing | — | `public double MinorSpacing { get ; }` |
| Property | MinorStartOverhang | — | `public double MinorStartOverhang { get ; }` |
| Property | OverallLength | — | `public double OverallLength { get ; }` |
| Property | OverallWidth | — | `public double OverallWidth { get ; }` |
| Property | SheetMass | — | `public double SheetMass { get ; set ; }` |
| Property | SheetMassUnit | — | `public double SheetMassUnit { get ; }` |