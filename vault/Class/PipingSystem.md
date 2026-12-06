---
type: PipingSystem
namespace: Autodesk.Revit.DB.Plumbing
version: 2026
members: 18
tags: [revit-api, class]
---

# PipingSystem

`Autodesk.Revit.DB.Plumbing.PipingSystem` · Revit 2026 · 18 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CanBeHydraulicLoopBoundary | — | `public static bool CanBeHydraulicLoopBoundary ( Element element )` |
| Method | Create | — | `` |
| Method | Create(Document, ElementId) | — | `public static PipingSystem Create ( Document ADocument , ElementId typeId )` |
| Method | Create(Document, ElementId, String) | — | `public static PipingSystem Create ( Document ADocument , ElementId typeId , string name )` |
| Method | CreateHydraulicSeparation | — | `public static ISet < ElementId > CreateHydraulicSeparation ( Document document , ISet < ElementId > pipeElementIds )` |
| Method | DeleteHydraulicSeparation | — | `public static void DeleteHydraulicSeparation ( Document document , ISet < ElementId > pipeElementIds )` |
| Method | GetFixtureUnits | — | `public double GetFixtureUnits ()` |
| Method | GetFlow | — | `public double GetFlow ()` |
| Method | GetPumpSets | — | `public ISet < ElementId > GetPumpSets ()` |
| Method | GetStaticPressure | — | `public double GetStaticPressure ()` |
| Method | GetVolume | — | `public double GetVolume ()` |
| Method | IsFlowServerMissing | — | `public bool IsFlowServerMissing ()` |
| Method | IsHydraulicLoopBoundary | — | `public static bool IsHydraulicLoopBoundary ( Element element )` |
| Method | IsPressureDropServerMissing | — | `public bool IsPressureDropServerMissing ()` |
| Property | BaseEquipmentConnector | — | `public Connector BaseEquipmentConnector { get ; set ; }` |
| Property | IsWellConnected | — | `public bool IsWellConnected { get ; }` |
| Property | PipingNetwork | — | `public ElementSet PipingNetwork { get ; }` |
| Property | SystemType | — | `public PipeSystemType SystemType { get ; }` |