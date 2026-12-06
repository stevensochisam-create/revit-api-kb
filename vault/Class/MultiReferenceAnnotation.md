---
type: MultiReferenceAnnotation
namespace: Autodesk.Revit.DB
version: 2026
members: 8
tags: [revit-api, class]
---

# MultiReferenceAnnotation

`Autodesk.Revit.DB.MultiReferenceAnnotation` · Revit 2026 · 8 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AreElementsValidForMultiReferenceAnnotation | — | `public static bool AreElementsValidForMultiReferenceAnnotation ( Document document , MultiReferenceAnnotationOptions options )` |
| Method | AreReferencesValidForLinearDimension | — | `public static bool AreReferencesValidForLinearDimension ( Document document , ElementId ownerViewId , MultiReferenceAnnotationOptions options )` |
| Method | AreReferencesValidForLinearFixedDimension | — | `public static bool AreReferencesValidForLinearFixedDimension ( Document document , ElementId ownerViewId , MultiReferenceAnnotationOptions options )` |
| Method | Create | — | `public static MultiReferenceAnnotation Create ( Document document , ElementId ownerViewId , MultiReferenceAnnotationOptions options )` |
| Method | Is3DViewValidForDimension | — | `public static bool Is3DViewValidForDimension ( Document document , ElementId ownerViewId , MultiReferenceAnnotationOptions options )` |
| Method | IsLinearFixedDimensionDirectionValid | — | `public static bool IsLinearFixedDimensionDirectionValid ( Document document , ElementId viewId , MultiReferenceAnnotationOptions options )` |
| Property | DimensionId | — | `public ElementId DimensionId { get ; }` |
| Property | TagId | — | `public ElementId TagId { get ; }` |