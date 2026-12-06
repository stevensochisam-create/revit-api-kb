---
type: Duct
namespace: Autodesk.Revit.DB.Mechanical
version: 2026
members: 10
tags: [revit-api, class]
---

# Duct

`Autodesk.Revit.DB.Mechanical.Duct` · Revit 2026 · 10 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Create | — | `` |
| Method | Create(Document, ElementId, ElementId, Connector, Connector) | — | `public static Duct Create ( Document document , ElementId ductTypeId , ElementId levelId , Connector startConnector , Connector endConnector )` |
| Method | Create(Document, ElementId, ElementId, Connector, XYZ) | — | `public static Duct Create ( Document document , ElementId ductTypeId , ElementId levelId , Connector startConnector , XYZ endPoint )` |
| Method | Create(Document, ElementId, ElementId, ElementId, XYZ, XYZ) | — | `public static Duct Create ( Document document , ElementId systemTypeId , ElementId ductTypeId , ElementId levelId , XYZ startPoint , XYZ endPoint )` |
| Method | CreatePlaceholder | — | `public static Duct CreatePlaceholder ( Document document , ElementId systemTypeId , ElementId ductTypeId , ElementId levelId , XYZ startPoint , XYZ endPoint )` |
| Method | IsDuctTypeId | — | `public static bool IsDuctTypeId ( Document document , ElementId ductTypeId )` |
| Method | IsHvacSystemTypeId | — | `public static bool IsHvacSystemTypeId ( Document document , ElementId systemTypeId )` |
| Method | SetSystemType | — | `public void SetSystemType ( ElementId systemTypeId )` |
| Property | DuctType | — | `public DuctType DuctType { get ; set ; }` |
| Property | IsPlaceholder | — | `public bool IsPlaceholder { get ; }` |