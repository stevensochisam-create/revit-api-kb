---
type: MultiReferenceAnnotationOptions
namespace: Autodesk.Revit.DB
version: 2026
members: 17
tags: [revit-api, class]
---

# MultiReferenceAnnotationOptions

`Autodesk.Revit.DB.MultiReferenceAnnotationOptions` · Revit 2026 · 17 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | MultiReferenceAnnotationOptions | — | `public MultiReferenceAnnotationOptions ( MultiReferenceAnnotationType multiReferenceAnnotationType )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | ElementsMatchReferenceCategory | — | `public bool ElementsMatchReferenceCategory ( ICollection < ElementId > elements )` |
| Method | GetAdditionalReferencesToDimension | — | `public IList < Reference > GetAdditionalReferencesToDimension ()` |
| Method | GetElementsToDimension | — | `public ICollection < ElementId > GetElementsToDimension ()` |
| Method | IsAllowedDimensionStyleType | — | `public bool IsAllowedDimensionStyleType ( DimensionStyleType dimensionStyleType )` |
| Method | ReferencesDontMatchReferenceCategory | — | `public bool ReferencesDontMatchReferenceCategory ( IList < Reference > references )` |
| Method | SetAdditionalReferencesToDimension | — | `public void SetAdditionalReferencesToDimension ( IList < Reference > referencesToDimension )` |
| Method | SetElementsToDimension | — | `public void SetElementsToDimension ( ICollection < ElementId > elementsToDimension )` |
| Property | DimensionLineDirection | — | `public XYZ DimensionLineDirection { get ; set ; }` |
| Property | DimensionLineOrigin | — | `public XYZ DimensionLineOrigin { get ; set ; }` |
| Property | DimensionPlaneNormal | — | `public XYZ DimensionPlaneNormal { get ; set ; }` |
| Property | DimensionStyleType | — | `public DimensionStyleType DimensionStyleType { get ; set ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | MultiReferenceAnnotationType | — | `public MultiReferenceAnnotationType MultiReferenceAnnotationType { get ; }` |
| Property | TagHasLeader | — | `public bool TagHasLeader { get ; set ; }` |
| Property | TagHeadPosition | — | `public XYZ TagHeadPosition { get ; set ; }` |