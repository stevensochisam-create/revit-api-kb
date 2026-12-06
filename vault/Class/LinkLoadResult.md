---
type: LinkLoadResult
namespace: Autodesk.Revit.DB
version: 2026
members: 17
tags: [revit-api, class]
---

# LinkLoadResult

`Autodesk.Revit.DB.LinkLoadResult` · Revit 2026 · 17 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | LinkLoadResult | — | `` |
| Constructor | LinkLoadResult | — | `public LinkLoadResult ()` |
| Constructor | LinkLoadResult(LinkLoadResult) | — | `public LinkLoadResult ( LinkLoadResult other )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetCentralModelName | — | `public ModelPath GetCentralModelName ()` |
| Method | GetExternalResourceReference | — | `public ExternalResourceReference GetExternalResourceReference ()` |
| Method | GetExternalResourceReferencesFromFailedLoads | — | `public IList < ExternalResourceReference > GetExternalResourceReferencesFromFailedLoads ()` |
| Method | GetLinkLoadResult | — | `public LinkLoadResult GetLinkLoadResult ( ExternalResourceReference matchExtResRef )` |
| Method | GetModelName | — | `public ModelPath GetModelName ()` |
| Method | GetNestedLinkLoadResults | — | `public IDictionary < string , LinkLoadResult > GetNestedLinkLoadResults ()` |
| Method | GetParentModelName | — | `public ModelPath GetParentModelName ()` |
| Method | IsCodeSuccess | — | `public static bool IsCodeSuccess ( LinkLoadResultType code )` |
| Property | ElementId | — | `public ElementId ElementId { get ; }` |
| Property | IsCircularLink | — | `public bool IsCircularLink { get ; }` |
| Property | IsNested | — | `public bool IsNested { get ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | LoadResult | — | `public LinkLoadResultType LoadResult { get ; }` |