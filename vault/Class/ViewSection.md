---
type: ViewSection
namespace: Autodesk.Revit.DB
version: 2026
members: 8
tags: [revit-api, class]
---

# ViewSection

`Autodesk.Revit.DB.ViewSection` · Revit 2026 · 8 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CreateCallout | — | `public static View CreateCallout ( Document document , ElementId parentViewId , ElementId viewFamilyTypeId , XYZ point1 , XYZ point2 )` |
| Method | CreateDetail | — | `public static ViewSection CreateDetail ( Document document , ElementId viewFamilyTypeId , BoundingBoxXYZ sectionBox )` |
| Method | CreateReferenceCallout | — | `public static void CreateReferenceCallout ( Document document , ElementId parentViewId , ElementId viewIdToReference , XYZ point1 , XYZ point2 )` |
| Method | CreateReferenceSection | — | `public static void CreateReferenceSection ( Document document , ElementId parentViewId , ElementId viewIdToReference , XYZ headPoint , XYZ tailPoint )` |
| Method | CreateSection | — | `public static ViewSection CreateSection ( Document document , ElementId viewFamilyTypeId , BoundingBoxXYZ sectionBox )` |
| Method | IsParentViewValidForCallout | — | `public static bool IsParentViewValidForCallout ( Document document , ElementId parentViewId )` |
| Method | IsSplitSection | — | `public bool IsSplitSection ()` |
| Method | IsViewFamilyTypeValidForCallout | — | `public static bool IsViewFamilyTypeValidForCallout ( Document document , ElementId viewFamilyTypeId , ElementId parentViewId )` |