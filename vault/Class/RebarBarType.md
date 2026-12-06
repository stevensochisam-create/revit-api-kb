---
type: RebarBarType
namespace: Autodesk.Revit.DB.Structure
version: 2026
members: 45
tags: [revit-api, class]
---

# RebarBarType

`Autodesk.Revit.DB.Structure.RebarBarType` · Revit 2026 · 45 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CanCrankParametersBeComputedUsingCrankAngledLength | — | `public bool CanCrankParametersBeComputedUsingCrankAngledLength ( ElementId rebarCrankTypeId , double crankAngledLength )` |
| Method | CanCrankParametersBeComputedUsingCrankOffsetLength | — | `public bool CanCrankParametersBeComputedUsingCrankOffsetLength ( ElementId rebarCrankTypeId , double crankOffsetLength )` |
| Method | CanCrankParametersBeComputedUsingCrankRatio | — | `public bool CanCrankParametersBeComputedUsingCrankRatio ( ElementId rebarCrankTypeId , double crankRatio )` |
| Method | CanCrankParametersBeComputedUsingCrankStraightLength | — | `public bool CanCrankParametersBeComputedUsingCrankStraightLength ( ElementId rebarCrankTypeId , double crankStraightLength )` |
| Method | Create | — | `public static RebarBarType Create ( Document ADoc )` |
| Method | CreateDefaultRebarBarType | — | `public static ElementId CreateDefaultRebarBarType ( Document ADoc )` |
| Method | GetAutoCalcHookLengths | — | `public bool GetAutoCalcHookLengths ( ElementId hookId )` |
| Method | GetAutoCalculatedCrank | — | `public bool GetAutoCalculatedCrank ( ElementId rebarCrankTypeId )` |
| Method | GetAutoCalculatedLapLength | — | `public bool GetAutoCalculatedLapLength ( ElementId rebarSpliceTypeId )` |
| Method | GetAutoCalculatedStaggerLength | — | `public bool GetAutoCalculatedStaggerLength ( ElementId rebarSpliceTypeId )` |
| Method | GetCrankAngledLength | — | `public double GetCrankAngledLength ( ElementId rebarCrankTypeId )` |
| Method | GetCrankLength | — | `public double GetCrankLength ( ElementId rebarCrankTypeId )` |
| Method | GetCrankOffsetLength | — | `public double GetCrankOffsetLength ( ElementId rebarCrankTypeId )` |
| Method | GetCrankRatio | — | `public double GetCrankRatio ( ElementId rebarCrankTypeId )` |
| Method | GetCrankStraightLength | — | `public double GetCrankStraightLength ( ElementId rebarCrankTypeId )` |
| Method | GetHookLength | — | `public double GetHookLength ( ElementId hookId )` |
| Method | GetHookOffsetLength | — | `public double GetHookOffsetLength ( ElementId hookId )` |
| Method | GetHookPermission | — | `public bool GetHookPermission ( ElementId hookId )` |
| Method | GetHookTangentLength | — | `public double GetHookTangentLength ( ElementId hookId )` |
| Method | GetLapLength | — | `public double GetLapLength ( ElementId rebarSpliceTypeId )` |
| Method | GetReinforcementRoundingManager | — | `public RebarRoundingManager GetReinforcementRoundingManager ()` |
| Method | GetStaggerLength | — | `public double GetStaggerLength ( ElementId rebarSpliceTypeId )` |
| Method | SetAutoCalcHookLengths | — | `public void SetAutoCalcHookLengths ( ElementId hookId , bool autoCalculated )` |
| Method | SetAutoCalculatedCrank | — | `public void SetAutoCalculatedCrank ( ElementId rebarCrankTypeId , bool autoCalculated )` |
| Method | SetAutoCalculatedLapLength | — | `public void SetAutoCalculatedLapLength ( ElementId rebarSpliceTypeId , bool autoCalculated )` |
| Method | SetAutoCalculatedStaggerLength | — | `public void SetAutoCalculatedStaggerLength ( ElementId rebarSpliceTypeId , bool autoCalculated )` |
| Method | SetBarTypeDiameters | — | `public void SetBarTypeDiameters ( BarTypeDiameterOptions diametersOptions )` |
| Method | SetCrankAngledLength | — | `public void SetCrankAngledLength ( ElementId rebarCrankTypeId , double crankAngledLength )` |
| Method | SetCrankLength | — | `public void SetCrankLength ( ElementId rebarCrankTypeId , double length )` |
| Method | SetCrankOffsetLength | — | `public void SetCrankOffsetLength ( ElementId rebarCrankTypeId , double crankOffsetLength )` |
| Method | SetCrankRatio | — | `public void SetCrankRatio ( ElementId rebarCrankTypeId , double crankRatio )` |
| Method | SetCrankStraightLength | — | `public void SetCrankStraightLength ( ElementId rebarCrankTypeId , double crankStraightLength )` |
| Method | SetHookLength | — | `public void SetHookLength ( ElementId hookId , double hookLength )` |
| Method | SetHookOffsetLength | — | `public void SetHookOffsetLength ( ElementId hookId , double newLength )` |
| Method | SetHookPermission | — | `public void SetHookPermission ( ElementId hookId , bool permission )` |
| Method | SetHookTangentLength | — | `public void SetHookTangentLength ( ElementId hookId , double newLength )` |
| Method | SetLapLength | — | `public void SetLapLength ( ElementId rebarSpliceTypeId , double lapLength )` |
| Method | SetStaggerLength | — | `public void SetStaggerLength ( ElementId rebarSpliceTypeId , double staggerLength )` |
| Property | BarModelDiameter | — | `public double BarModelDiameter { get ; set ; }` |
| Property | BarNominalDiameter | — | `public double BarNominalDiameter { get ; set ; }` |
| Property | DeformationType | — | `public RebarDeformationType DeformationType { get ; set ; }` |
| Property | MaximumBendRadius | — | `public double MaximumBendRadius { get ; set ; }` |
| Property | StandardBendDiameter | — | `public double StandardBendDiameter { get ; set ; }` |
| Property | StandardHookBendDiameter | — | `public double StandardHookBendDiameter { get ; set ; }` |
| Property | StirrupTieBendDiameter | — | `public double StirrupTieBendDiameter { get ; set ; }` |