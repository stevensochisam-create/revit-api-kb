---
type: WorksharingUtils
namespace: Autodesk.Revit.DB
version: 2026
members: 16
tags: [revit-api, class]
---

# WorksharingUtils

`Autodesk.Revit.DB.WorksharingUtils` · Revit 2026 · 16 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CheckoutElements | — | `` |
| Method | CheckoutElements(Document, ICollection<ElementId>) | — | `public static ICollection < ElementId > CheckoutElements ( Document document , ICollection < ElementId > elementsToCheckout )` |
| Method | CheckoutElements(Document, ISet<ElementId>, TransactWithCentralOptions) | — | `public static ISet < ElementId > CheckoutElements ( Document document , ISet < ElementId > elementsToCheckout , TransactWithCentralOptions options )` |
| Method | CheckoutWorksets | — | `` |
| Method | CheckoutWorksets(Document, ICollection<WorksetId>) | — | `public static ICollection < WorksetId > CheckoutWorksets ( Document document , ICollection < WorksetId > worksetsToCheckout )` |
| Method | CheckoutWorksets(Document, ISet<WorksetId>, TransactWithCentralOptions) | — | `public static ISet < WorksetId > CheckoutWorksets ( Document document , ISet < WorksetId > worksetsToCheckout , TransactWithCentralOptions options )` |
| Method | CreateNewLocal | — | `public static void CreateNewLocal ( ModelPath sourcePath , ModelPath targetPath )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetCheckoutStatus | — | `` |
| Method | GetCheckoutStatus(Document, ElementId) | — | `public static CheckoutStatus GetCheckoutStatus ( Document document , ElementId elementId )` |
| Method | GetCheckoutStatus(Document, ElementId, String) | — | `public static CheckoutStatus GetCheckoutStatus ( Document document , ElementId elementId , out string owner )` |
| Method | GetModelUpdatesStatus | — | `public static ModelUpdatesStatus GetModelUpdatesStatus ( Document document , ElementId elementId )` |
| Method | GetUserWorksetInfo | — | `public static IList < WorksetPreview > GetUserWorksetInfo ( ModelPath path )` |
| Method | GetWorksharingTooltipInfo | — | `public static WorksharingTooltipInfo GetWorksharingTooltipInfo ( Document document , ElementId elementId )` |
| Method | RelinquishOwnership | — | `public static RelinquishedItems RelinquishOwnership ( Document document , RelinquishOptions generalCategories , TransactWithCentralOptions options )` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |