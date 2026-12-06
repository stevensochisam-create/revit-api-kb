---
type: CriticalPathCollector
namespace: Autodesk.Revit.DB.Analysis
version: 2026
members: 9
tags: [revit-api, class]
---

# CriticalPathCollector

`Autodesk.Revit.DB.Analysis.CriticalPathCollector` · Revit 2026 · 9 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | CriticalPathCollector | — | `public CriticalPathCollector ( Document doc , MEPNetworkSegmentId segmentId )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetBasicIEnumerator | — | `internal virtual IEnumerator GetBasicIEnumerator ()` |
| Method | GetCalculatedFlow | — | `public double GetCalculatedFlow ()` |
| Method | GetCalculatedPressureDrop | — | `public double GetCalculatedPressureDrop ()` |
| Method | GetCriticalPathCollectorIterator | — | `public CriticalPathIterator GetCriticalPathCollectorIterator ()` |
| Method | GetEnumerator | — | `public virtual IEnumerator < MEPNetworkSegmentId > GetEnumerator ()` |
| Method | ToNetworkSegmentIds | — | `public IList < MEPNetworkSegmentId > ToNetworkSegmentIds ()` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |