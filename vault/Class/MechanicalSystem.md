---
type: MechanicalSystem
namespace: Autodesk.Revit.DB.Mechanical
version: 2026
members: 10
tags: [revit-api, class]
---

# MechanicalSystem

`Autodesk.Revit.DB.Mechanical.MechanicalSystem` · Revit 2026 · 10 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Create | — | `` |
| Method | Create(Document, ElementId) | — | `public static MechanicalSystem Create ( Document ADocument , ElementId typeId )` |
| Method | Create(Document, ElementId, String) | — | `public static MechanicalSystem Create ( Document ADocument , ElementId typeId , string name )` |
| Method | GetFlow | — | `public double GetFlow ()` |
| Method | GetStaticPressure | — | `public double GetStaticPressure ()` |
| Method | IsPressureDropServerMissing | — | `public bool IsPressureDropServerMissing ()` |
| Property | BaseEquipmentConnector | — | `public Connector BaseEquipmentConnector { get ; set ; }` |
| Property | DuctNetwork | — | `public ElementSet DuctNetwork { get ; }` |
| Property | IsWellConnected | — | `public bool IsWellConnected { get ; }` |
| Property | SystemType | — | `public DuctSystemType SystemType { get ; }` |