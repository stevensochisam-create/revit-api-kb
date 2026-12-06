---
type: MEPNetworkIterator
namespace: Autodesk.Revit.DB.Analysis
version: 2026
members: 16
tags: [revit-api, class]
---

# MEPNetworkIterator

`Autodesk.Revit.DB.Analysis.MEPNetworkIterator` · Revit 2026 · 16 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | MEPNetworkIterator | — | `` |
| Constructor | MEPNetworkIterator(Document, MEPAnalyticalModelData, ConnectorDomainType) | — | `public MEPNetworkIterator ( Document pADoc , MEPAnalyticalModelData seed , ConnectorDomainType eDomain )` |
| Constructor | MEPNetworkIterator(Document, MEPAnalyticalNode, MEPAnalyticalSegment) | — | `public MEPNetworkIterator ( Document pADoc , MEPAnalyticalNode startNode , MEPAnalyticalSegment startSegment )` |
| Constructor | MEPNetworkIterator(Document, MEPAnalyticalSegment) | — | `public MEPNetworkIterator ( Document pADoc , MEPAnalyticalSegment startSegment )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | End | — | `public bool End ()` |
| Method | GetAnalyticalModelData | — | `public MEPAnalyticalModelData GetAnalyticalModelData ()` |
| Method | GetAnalyticalNode | — | `public MEPAnalyticalNode GetAnalyticalNode ()` |
| Method | GetAnalyticalSegment | — | `public MEPAnalyticalSegment GetAnalyticalSegment ()` |
| Method | GetOtherAnalyticalNode | — | `public MEPAnalyticalNode GetOtherAnalyticalNode ()` |
| Method | Next | — | `public void Next ()` |
| Method | Start | — | `public void Start ()` |
| Property | CurrentElementId | — | `public ElementId CurrentElementId { get ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | SystemClassification | — | `public MEPSystemClassification SystemClassification { get ; set ; }` |
| Property | SystemId | — | `public ElementId SystemId { get ; set ; }` |