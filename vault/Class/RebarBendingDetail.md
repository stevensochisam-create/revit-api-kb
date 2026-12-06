---
type: RebarBendingDetail
namespace: Autodesk.Revit.DB.Structure
version: 2026
members: 19
tags: [revit-api, class]
---

# RebarBendingDetail

`Autodesk.Revit.DB.Structure.RebarBendingDetail` · Revit 2026 · 19 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AddHosts | — | `public static void AddHosts ( Element bendingDetail , IList < Reference > references )` |
| Method | Create | — | `public static Element Create ( Document document , ElementId viewId , ElementId reinforcementElementId , int reinforcementElementSubelementKey , RebarBendingDetailType bendingDetailType , XYZ position , double rotation )` |
| Method | GetHost | — | `public static Reference GetHost ( Element bendingDetail )` |
| Method | GetHosts | — | `public static IList < Reference > GetHosts ( Element bendingDetail )` |
| Method | GetPosition | — | `public static XYZ GetPosition ( Element bendingDetail )` |
| Method | GetRotation | — | `public static double GetRotation ( Element bendingDetail )` |
| Method | GetTagRelativePosition | — | `public static XYZ GetTagRelativePosition ( Element bendingDetail )` |
| Method | GetTagRelativeRotation | — | `public static double GetTagRelativeRotation ( Element bendingDetail )` |
| Method | IsBendingDetail | — | `public static bool IsBendingDetail ( Element bendingDetail )` |
| Method | IsRealisticBendingDetail | — | `public static bool IsRealisticBendingDetail ( Element bendingDetail )` |
| Method | IsSchematicBendingDetail | — | `public static bool IsSchematicBendingDetail ( Element bendingDetail )` |
| Method | RemoveHosts | — | `public static void RemoveHosts ( Element bendingDetail , IList < Reference > references )` |
| Method | ResetAnnotationPositions | — | `public static void ResetAnnotationPositions ( Element bendingDetail )` |
| Method | ResetTagRelativePosition | — | `public static void ResetTagRelativePosition ( Element bendingDetail )` |
| Method | SetHost | — | `public static void SetHost ( Element bendingDetail , Reference reference )` |
| Method | SetPosition | — | `public static void SetPosition ( Element bendingDetail , XYZ position )` |
| Method | SetRotation | — | `public static void SetRotation ( Element bendingDetail , double rotation )` |
| Method | SetTagRelativePosition | — | `public static void SetTagRelativePosition ( Element bendingDetail , XYZ relativeOffset )` |
| Method | SetTagRelativeRotation | — | `public static void SetTagRelativeRotation ( Element bendingDetail , double rotation )` |