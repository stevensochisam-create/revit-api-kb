---
type: ZoneEquipment
namespace: Autodesk.Revit.DB.Mechanical
version: 2026
members: 6
tags: [revit-api, class]
---

# ZoneEquipment

`Autodesk.Revit.DB.Mechanical.ZoneEquipment` · Revit 2026 · 6 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Create | — | `public static ZoneEquipment Create ( Document document , string name )` |
| Method | GetAssociatedZoneEquipment | — | `` |
| Method | GetAssociatedZoneEquipment(Document, ElementId) | — | `public static ISet < ElementId > GetAssociatedZoneEquipment ( Document document , ElementId spaceElementId )` |
| Method | GetAssociatedZoneEquipment(Document, ISet<ElementId>) | — | `public static ISet < ElementId > GetAssociatedZoneEquipment ( Document document , ISet < ElementId > spaces )` |
| Method | GetZoneEquipmentData | — | `public ZoneEquipmentData GetZoneEquipmentData ()` |
| Method | MoveSpaceToEquipment | — | `public static void MoveSpaceToEquipment ( Document document , ISet < ElementId > analyticalSpaceSet , ElementId originalZoneEquipmentId , ElementId targetZoneEquipmentId )` |