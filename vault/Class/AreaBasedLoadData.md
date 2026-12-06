---
type: AreaBasedLoadData
namespace: Autodesk.Revit.DB.Electrical
version: 2026
members: 21
tags: [revit-api, class]
---

# AreaBasedLoadData

`Autodesk.Revit.DB.Electrical.AreaBasedLoadData` · Revit 2026 · 21 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AddElectricalLoadArea | — | `public void AddElectricalLoadArea ( ElementId electricalLoadAreaId )` |
| Method | CanConnectToUpstreamNode | — | `public bool CanConnectToUpstreamNode ( ElementId upstreamNodeId )` |
| Method | CanDisconnectFromUpstreamNode | — | `public bool CanDisconnectFromUpstreamNode ()` |
| Method | ConnectToUpstreamNode | — | `public void ConnectToUpstreamNode ( ElementId upstreamNodeId )` |
| Method | DisconnectFromUpstreamNode | — | `public void DisconnectFromUpstreamNode ()` |
| Method | GetElectricalLoadAreas | — | `public ISet < ElementId > GetElectricalLoadAreas ()` |
| Method | GetUpstreamNodeId | — | `public ElementId GetUpstreamNodeId ()` |
| Method | RemoveElectricalLoadArea | — | `public void RemoveElectricalLoadArea ( ElementId electricalLoadAreaId )` |
| Property | ApparentLoad | — | `public double ApparentLoad { get ; }` |
| Property | ApparentPowerDensity | — | `public double ApparentPowerDensity { get ; }` |
| Property | AreaBasedLoadType | — | `public ElementId AreaBasedLoadType { get ; set ; }` |
| Property | ConnectedPhases | — | `public ElectricalConnectedPhases ConnectedPhases { get ; }` |
| Property | Current | — | `public double Current { get ; }` |
| Property | LoadClassification | — | `public ElementId LoadClassification { get ; }` |
| Property | LoadDensity | — | `public double LoadDensity { get ; }` |
| Property | LoadType | — | `public ElectricalLoadType LoadType { get ; }` |
| Property | PhasesNumber | — | `public int PhasesNumber { get ; set ; }` |
| Property | PowerFactor | — | `public double PowerFactor { get ; }` |
| Property | PowerFactorState | — | `public PowerFactorStateType PowerFactorState { get ; }` |
| Property | TrueLoad | — | `public double TrueLoad { get ; }` |
| Property | Voltage | — | `public double Voltage { get ; set ; }` |