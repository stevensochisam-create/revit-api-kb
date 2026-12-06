---
type: MechanicalEquipmentSet
namespace: Autodesk.Revit.DB.Mechanical
version: 2026
members: 9
tags: [revit-api, class]
---

# MechanicalEquipmentSet

`Autodesk.Revit.DB.Mechanical.MechanicalEquipmentSet` · Revit 2026 · 9 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Add | — | `public void Add ( ISet < ElementId > elemIds )` |
| Method | AreElementsNotConnectedInSeries | — | `public static bool AreElementsNotConnectedInSeries ( Document document , ISet < ElementId > elemIds )` |
| Method | AreValidMembers | — | `public static bool AreValidMembers ( Document document , ISet < ElementId > memberIds )` |
| Method | Create | — | `public static MechanicalEquipmentSet Create ( Document document , ElementId typeId , ISet < ElementId > memberIds )` |
| Method | GetMembers | — | `public ISet < ElementId > GetMembers ()` |
| Method | Remove | — | `public void Remove ( ISet < ElementId > elemIds )` |
| Property | Classification | — | `public EquipmentClassification Classification { get ; }` |
| Property | OnDuty | — | `public int OnDuty { get ; set ; }` |
| Property | OnStandby | — | `public int OnStandby { get ; set ; }` |