---
type: ViewSheet
namespace: Autodesk.Revit.DB
version: 2026
members: 20
tags: [revit-api, class]
---

# ViewSheet

`Autodesk.Revit.DB.ViewSheet` · Revit 2026 · 20 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CanBeDuplicated | — | `public bool CanBeDuplicated ( SheetDuplicateOption duplicateOption )` |
| Method | ConvertToRealSheet | — | `public void ConvertToRealSheet ( ElementId titleBlockTypeId )` |
| Method | Create | — | `public static ViewSheet Create ( Document document , ElementId titleBlockTypeId )` |
| Method | CreatePlaceholder | — | `public static ViewSheet CreatePlaceholder ( Document aDoc )` |
| Method | DeleteViewport | — | `public void DeleteViewport ( Viewport viewport )` |
| Method | Duplicate | — | `` |
| Method | Duplicate(SheetDuplicateOption) | — | `public ElementId Duplicate ( SheetDuplicateOption duplicateOption )` |
| Method | GetAdditionalRevisionIds | — | `public ICollection < ElementId > GetAdditionalRevisionIds ()` |
| Method | GetAllPlacedViews | — | `public ISet < ElementId > GetAllPlacedViews ()` |
| Method | GetAllRevisionCloudIds | — | `public ISet < ElementId > GetAllRevisionCloudIds ()` |
| Method | GetAllRevisionIds | — | `public IList < ElementId > GetAllRevisionIds ()` |
| Method | GetAllViewports | — | `public ICollection < ElementId > GetAllViewports ()` |
| Method | GetCurrentRevision | — | `public ElementId GetCurrentRevision ()` |
| Method | GetRevisionCloudNumberOnSheet | — | `public string GetRevisionCloudNumberOnSheet ( ElementId revisionCloudId )` |
| Method | GetRevisionNumberOnSheet | — | `public string GetRevisionNumberOnSheet ( ElementId revisionId )` |
| Method | SetAdditionalRevisionIds | — | `public void SetAdditionalRevisionIds ( ICollection < ElementId > projectRevisionIds )` |
| Property | IsPlaceholder | — | `public bool IsPlaceholder { get ; }` |
| Property | SheetCollectionId | — | `public ElementId SheetCollectionId { get ; set ; }` |
| Property | SheetNumber | — | `public string SheetNumber { get ; set ; }` |
| Property | SheetTitleBlockId | — | `public ElementId SheetTitleBlockId { get ; set ; }` |