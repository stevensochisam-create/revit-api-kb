---
type: FlexDuct
namespace: Autodesk.Revit.DB.Mechanical
version: 2026
members: 9
tags: [revit-api, class]
---

# FlexDuct

`Autodesk.Revit.DB.Mechanical.FlexDuct` · Revit 2026 · 9 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Create | — | `` |
| Method | Create(Document, ElementId, ElementId, ElementId, IList<XYZ>) | — | `public static FlexDuct Create ( Document document , ElementId systemTypeId , ElementId ductTypeId , ElementId levelId , IList < XYZ > points )` |
| Method | Create(Document, ElementId, ElementId, ElementId, XYZ, XYZ, IList<XYZ>) | — | `public static FlexDuct Create ( Document document , ElementId systemTypeId , ElementId ductTypeId , ElementId levelId , XYZ startTangent , XYZ endTangent , IList < XYZ > points )` |
| Method | IsFlexDuctTypeId | — | `public static bool IsFlexDuctTypeId ( Document document , ElementId ductTypeId )` |
| Method | IsHVACSystemTypeId | — | `public static bool IsHVACSystemTypeId ( Document document , ElementId systemTypeId )` |
| Property | EndTangent | — | `public XYZ EndTangent { get ; set ; }` |
| Property | FlexDuctType | — | `public FlexDuctType FlexDuctType { get ; set ; }` |
| Property | Points | — | `public IList < XYZ > Points { get ; set ; }` |
| Property | StartTangent | — | `public XYZ StartTangent { get ; set ; }` |