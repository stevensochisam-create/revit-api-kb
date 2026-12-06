---
type: MEPAnalyticalSegment
namespace: Autodesk.Revit.DB.Analysis
version: 2026
members: 23
tags: [revit-api, class]
---

# MEPAnalyticalSegment

`Autodesk.Revit.DB.Analysis.MEPAnalyticalSegment` · Revit 2026 · 23 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetFlowCharacteristics | — | `public string GetFlowCharacteristics ( Document doc )` |
| Method | GetFlowConvergenceCharacteristic | — | `public FlowConvergenceCharacteristic GetFlowConvergenceCharacteristic ( Document doc , out FlowPositionCharacteristic outPosition )` |
| Method | GetFlowTransitionCharacteristic | — | `public FlowTransitionCharacteristic GetFlowTransitionCharacteristic ( Document doc )` |
| Method | GetLossCoefficientOverride | — | `public double GetLossCoefficientOverride ()` |
| Method | GetNetworkSegmentId | — | `public MEPNetworkSegmentId GetNetworkSegmentId ()` |
| Method | GetPressureDropOverride | — | `public double GetPressureDropOverride ()` |
| Method | IsSegmentOverridable | — | `public bool IsSegmentOverridable ()` |
| Method | SetLossCoefficientOverride | — | `public void SetLossCoefficientOverride ( MEPAnalyticalModelData analyticalModel , double lossCoefficient )` |
| Method | SetOverrideType | — | `public void SetOverrideType ( MEPAnalyticalModelData analyticalModel , SegmentOverrideType overrideType )` |
| Method | SetPressureDropOverride | — | `public void SetPressureDropOverride ( MEPAnalyticalModelData analyticalModel , double pressureDrop )` |
| Property | Area | — | `public double Area { get ; }` |
| Property | DemandFlow | — | `public double DemandFlow { get ; }` |
| Property | DomainType | — | `public ConnectorDomainType DomainType { get ; }` |
| Property | EndNode | — | `public int EndNode { get ; }` |
| Property | Id | — | `public int Id { get ; }` |
| Property | InnerDiameter | — | `public double InnerDiameter { get ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | OverrideType | — | `public SegmentOverrideType OverrideType { get ; }` |
| Property | RevitElementId | — | `public ElementId RevitElementId { get ; }` |
| Property | Roughness | — | `public double Roughness { get ; }` |
| Property | SegmentType | — | `public MEPAnalyticalSegmentType SegmentType { get ; }` |
| Property | StartNode | — | `public int StartNode { get ; }` |