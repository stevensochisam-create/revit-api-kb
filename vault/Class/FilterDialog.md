---
type: FilterDialog
namespace: Autodesk.Revit.UI
version: 2026
members: 9
tags: [revit-api, class]
---

# FilterDialog

`Autodesk.Revit.UI.FilterDialog` · Revit 2026 · 9 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | FilterDialog | — | `` |
| Constructor | FilterDialog(Document, ElementId) | — | `public FilterDialog ( Document doc , ElementId filterToSelect )` |
| Constructor | FilterDialog(Document, String) | — | `public FilterDialog ( Document doc , string name )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | Show | — | `public void Show ()` |
| Property | FilterToSelect | — | `public ElementId FilterToSelect { get ; set ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | NewFilterId | — | `public ElementId NewFilterId { get ; }` |
| Property | NewFilterName | — | `public string NewFilterName { get ; set ; }` |