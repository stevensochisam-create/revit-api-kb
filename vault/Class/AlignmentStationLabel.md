---
type: AlignmentStationLabel
namespace: Autodesk.Revit.DB.Infrastructure
version: 2026
members: 15
tags: [revit-api, class]
---

# AlignmentStationLabel

`Autodesk.Revit.DB.Infrastructure.AlignmentStationLabel` · Revit 2026 · 15 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Create | — | `public static AlignmentStationLabel Create ( Alignment alignment , View view , AlignmentStationLabelOptions options )` |
| Method | CreateRecommendedTypeForSet | — | `public static ElementId CreateRecommendedTypeForSet ( Document document )` |
| Method | CreateSet | — | `public static ICollection < AlignmentStationLabel > CreateSet ( Alignment alignment , View view , AlignmentStationLabelSetOptions options )` |
| Method | Get | — | `public static AlignmentStationLabel Get ( Element element )` |
| Method | GetAlignmentStationLabels | — | `` |
| Method | GetAlignmentStationLabels(Alignment) | — | `public static ICollection < AlignmentStationLabel > GetAlignmentStationLabels ( Alignment alignment )` |
| Method | GetAlignmentStationLabels(Alignment, ElementId) | — | `public static ICollection < AlignmentStationLabel > GetAlignmentStationLabels ( Alignment alignment , ElementId viewId )` |
| Method | IsRecommendedTypeForSet | — | `public static bool IsRecommendedTypeForSet ( Element type )` |
| Method | IsValid | — | `` |
| Method | IsValid | — | `public bool IsValid ()` |
| Method | IsValid(Element) | — | `public static bool IsValid ( Element element )` |
| Method | IsValidType | — | `public static bool IsValidType ( Element type )` |
| Property | AlignmentId | — | `public ElementId AlignmentId { get ; }` |
| Property | Element | — | `public Element Element { get ; }` |
| Property | Station | — | `public double Station { get ; set ; }` |