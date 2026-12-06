---
type: DisplacementElement
namespace: Autodesk.Revit.DB
version: 2026
members: 25
tags: [revit-api, class]
---

# DisplacementElement

`Autodesk.Revit.DB.DisplacementElement` · Revit 2026 · 25 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CanCategoryBeDisplaced | — | `public static bool CanCategoryBeDisplaced ( ElementId categoryId )` |
| Method | CanElementsBeAddedToDisplacementSet | — | `public bool CanElementsBeAddedToDisplacementSet ( ICollection < ElementId > toDisplace )` |
| Method | CanElementsBeDisplaced | — | `` |
| Method | CanElementsBeDisplaced(View, ICollection<ElementId>) | — | `public static bool CanElementsBeDisplaced ( View view , ICollection < ElementId > elementIds )` |
| Method | CanElementsBeDisplaced(View, ICollection<ElementId>, ElementId) | — | `public static bool CanElementsBeDisplaced ( View view , ICollection < ElementId > elementIds , out ElementId commonDisplacedElementId )` |
| Method | Create | — | `public static DisplacementElement Create ( Document document , ICollection < ElementId > elementsToDisplace , XYZ displacement , View ownerDBView , DisplacementElement parentDisplacementElement )` |
| Method | GetAbsoluteDisplacement | — | `public XYZ GetAbsoluteDisplacement ()` |
| Method | GetAdditionalElementsToDisplace | — | `public static ICollection < ElementId > GetAdditionalElementsToDisplace ( Document document , View view , ElementId idToDisplace )` |
| Method | GetChildren | — | `public IList < DisplacementElement > GetChildren ()` |
| Method | GetDisplacedElementIds | — | `` |
| Method | GetDisplacedElementIds | — | `public ICollection < ElementId > GetDisplacedElementIds ()` |
| Method | GetDisplacedElementIds(View) | — | `public static ICollection < ElementId > GetDisplacedElementIds ( View view )` |
| Method | GetDisplacedElementIdsFromAllChildren | — | `public ICollection < ElementId > GetDisplacedElementIdsFromAllChildren ()` |
| Method | GetDisplacementElementId | — | `public static ElementId GetDisplacementElementId ( View view , ElementId id )` |
| Method | GetDisplacementElementIds | — | `public static ICollection < ElementId > GetDisplacementElementIds ( View view )` |
| Method | GetRelativeDisplacement | — | `public XYZ GetRelativeDisplacement ()` |
| Method | IsAllowedAsDisplacedElement | — | `public static bool IsAllowedAsDisplacedElement ( Element element )` |
| Method | IsElementDisplacedInView | — | `public static bool IsElementDisplacedInView ( View view , ElementId id )` |
| Method | IsNotEmpty | — | `public static bool IsNotEmpty ( ICollection < ElementId > elementIds )` |
| Method | IsValidAsParentInView | — | `public static bool IsValidAsParentInView ( View view , DisplacementElement parent )` |
| Method | RemoveDisplacedElement | — | `public void RemoveDisplacedElement ( Element ElemToRemove )` |
| Method | ResetDisplacedElements | — | `public void ResetDisplacedElements ()` |
| Method | SetDisplacedElementIds | — | `public void SetDisplacedElementIds ( ICollection < ElementId > displacedElemIds )` |
| Method | SetRelativeDisplacement | — | `public void SetRelativeDisplacement ( XYZ displacement )` |
| Property | ParentId | — | `public ElementId ParentId { get ; }` |