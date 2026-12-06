---
type: AnalyticalPowerDistributableNodeData
namespace: Autodesk.Revit.DB.Electrical
version: 2026
members: 8
tags: [revit-api, class]
---

# AnalyticalPowerDistributableNodeData

`Autodesk.Revit.DB.Electrical.AnalyticalPowerDistributableNodeData` · Revit 2026 · 8 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | GetAllAvailableConnectedPhasesOnDownstream | — | `public IList < ElectricalConnectedPhases > GetAllAvailableConnectedPhasesOnDownstream ( ElementId id )` |
| Method | GetApparentPerPhaseResults | — | `public ElectricalPerPhaseData GetApparentPerPhaseResults ()` |
| Method | GetConnectedPhasesOnDownstream | — | `public ElectricalConnectedPhases GetConnectedPhasesOnDownstream ( ElementId id )` |
| Method | GetDemandPerPhaseResults | — | `public ElectricalPerPhaseData GetDemandPerPhaseResults ()` |
| Method | SetConnectedPhasesOnDownstream | — | `public void SetConnectedPhasesOnDownstream ( ElementId id , ElectricalConnectedPhases connectedPhases )` |
| Property | AssignedPhasesNumber | — | `public int AssignedPhasesNumber { get ; }` |
| Property | AssignedVoltage | — | `public double AssignedVoltage { get ; }` |
| Property | DistributionSystem | — | `public ElementId DistributionSystem { get ; set ; }` |