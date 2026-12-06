---
type: UIDocument
namespace: Autodesk.Revit.UI
version: 2026
members: 32
tags: [revit-api, class]
---

# UIDocument

`Autodesk.Revit.UI.UIDocument` · Revit 2026 · 32 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | UIDocument | — | `public UIDocument ( Document document )` |
| Method | CanPlaceElementType | — | `public bool CanPlaceElementType ( ElementType elementType )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetOpenUIViews | — | `public IList < UIView > GetOpenUIViews ()` |
| Method | GetPlacementTypes | — | `public IList < FaceBasedPlacementType > GetPlacementTypes ( FamilySymbol familySymbol , View pDBView )` |
| Method | GetRevitUIFamilyLoadOptions | — | `public static IFamilyLoadOptions GetRevitUIFamilyLoadOptions ()` |
| Method | GetSketchGalleryOptions | — | `public IList < SketchGalleryOptions > GetSketchGalleryOptions ( FamilySymbol familySymbol )` |
| Method | PostRequestForElementTypePlacement | — | `public void PostRequestForElementTypePlacement ( ElementType elementType )` |
| Method | PromptForFamilyInstancePlacement | — | `` |
| Method | PromptForFamilyInstancePlacement(FamilySymbol) | — | `public void PromptForFamilyInstancePlacement ( FamilySymbol familySymbol )` |
| Method | PromptForFamilyInstancePlacement(FamilySymbol, PromptForFamilyInstancePlacementOptions) | — | `public void PromptForFamilyInstancePlacement ( FamilySymbol familySymbol , PromptForFamilyInstancePlacementOptions options )` |
| Method | PromptToMatchElementType | — | `public void PromptToMatchElementType ( ElementType elementType )` |
| Method | PromptToPlaceElementTypeOnLegendView | — | `public void PromptToPlaceElementTypeOnLegendView ( ElementType elementType )` |
| Method | PromptToPlaceViewOnSheet | — | `public void PromptToPlaceViewOnSheet ( View view , bool allowReplaceExistingSheetViewport )` |
| Method | RefreshActiveView | — | `public void RefreshActiveView ()` |
| Method | RequestViewChange | — | `public void RequestViewChange ( View view )` |
| Method | SaveAndClose | — | `public bool SaveAndClose ()` |
| Method | SaveAs | — | `` |
| Method | SaveAs | — | `public void SaveAs ()` |
| Method | SaveAs(UISaveAsOptions) | — | `public void SaveAs ( UISaveAsOptions options )` |
| Method | ShowElements | — | `` |
| Method | ShowElements(Element) | — | `public void ShowElements ( Element element )` |
| Method | ShowElements(ElementId) | — | `public void ShowElements ( ElementId elementId )` |
| Method | ShowElements(ElementSet) | — | `public void ShowElements ( ElementSet elements )` |
| Method | ShowElements(ICollection<ElementId>) | — | `public void ShowElements ( ICollection < ElementId > elementIds )` |
| Method | UpdateAllOpenViews | — | `public void UpdateAllOpenViews ()` |
| Property | ActiveGraphicalView | — | `public View ActiveGraphicalView { get ; }` |
| Property | ActiveView | — | `public View ActiveView { get ; set ; }` |
| Property | Application | — | `public UIApplication Application { get ; }` |
| Property | Document | — | `public Document Document { get ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | Selection | — | `public Selection Selection { get ; }` |