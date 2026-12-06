---
type: BrowserOrganization
namespace: Autodesk.Revit.DB
version: 2026
members: 10
tags: [revit-api, class]
---

# BrowserOrganization

`Autodesk.Revit.DB.BrowserOrganization` · Revit 2026 · 10 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AreFiltersSatisfied | — | `public bool AreFiltersSatisfied ( ElementId elementId )` |
| Method | GetCurrentBrowserOrganizationForPanelSchedules | — | `public static BrowserOrganization GetCurrentBrowserOrganizationForPanelSchedules ( Document document )` |
| Method | GetCurrentBrowserOrganizationForSchedules | — | `public static BrowserOrganization GetCurrentBrowserOrganizationForSchedules ( Document document )` |
| Method | GetCurrentBrowserOrganizationForSheets | — | `public static BrowserOrganization GetCurrentBrowserOrganizationForSheets ( Document document )` |
| Method | GetCurrentBrowserOrganizationForViews | — | `public static BrowserOrganization GetCurrentBrowserOrganizationForViews ( Document document )` |
| Method | GetFolderItems | — | `public IList < FolderItemInfo > GetFolderItems ( ElementId elementId )` |
| Method | GetSortingParameterIdPath | — | `public IList < ElementId > GetSortingParameterIdPath ()` |
| Property | SortingOrder | — | `public SortingOrder SortingOrder { get ; }` |
| Property | SortingParameterId | — | `[ ObsoleteAttribute ("This property is deprecated in Revit 2026 and may be removed in a later version of Revit. We suggest you use the 'getSortingParameterIdPath' method instead.")] public ElementId SortingParameterId { ` |
| Property | Type | — | `public BrowserOrganizationType Type { get ; }` |