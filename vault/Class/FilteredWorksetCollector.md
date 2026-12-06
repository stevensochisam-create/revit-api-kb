---
type: FilteredWorksetCollector
namespace: Autodesk.Revit.DB
version: 2026
members: 13
tags: [revit-api, class]
---

# FilteredWorksetCollector

`Autodesk.Revit.DB.FilteredWorksetCollector` · Revit 2026 · 13 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | FilteredWorksetCollector | — | `public FilteredWorksetCollector ( Document document )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | FirstWorkset | — | `public Workset FirstWorkset ()` |
| Method | FirstWorksetId | — | `public WorksetId FirstWorksetId ()` |
| Method | GetBasicIEnumerator | — | `internal virtual IEnumerator GetBasicIEnumerator ()` |
| Method | GetEnumerator | — | `public virtual IEnumerator < Workset > GetEnumerator ()` |
| Method | GetWorksetIdIterator | — | `public FilteredWorksetIdIterator GetWorksetIdIterator ()` |
| Method | GetWorksetIterator | — | `public FilteredWorksetIterator GetWorksetIterator ()` |
| Method | OfKind | — | `public FilteredWorksetCollector OfKind ( WorksetKind worksetKind )` |
| Method | ToWorksetIds | — | `public ICollection < WorksetId > ToWorksetIds ()` |
| Method | ToWorksets | — | `public IList < Workset > ToWorksets ()` |
| Method | WherePasses | — | `public FilteredWorksetCollector WherePasses ( WorksetFilter filter )` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |