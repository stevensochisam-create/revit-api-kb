---
type: TemporaryGraphicsManager
namespace: Autodesk.Revit.DB
version: 2026
members: 10
tags: [revit-api, class]
---

# TemporaryGraphicsManager

`Autodesk.Revit.DB.TemporaryGraphicsManager` · Revit 2026 · 10 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AddControl | — | `public int AddControl ( InCanvasControlData data , ElementId ownerViewId )` |
| Method | Clear | — | `public void Clear ()` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetAll | — | `public ICollection < int > GetAll ()` |
| Method | GetTemporaryGraphicsManager | — | `public static TemporaryGraphicsManager GetTemporaryGraphicsManager ( Document document )` |
| Method | RemoveControl | — | `public void RemoveControl ( int index )` |
| Method | SetTooltip | — | `public void SetTooltip ( int index , string tooltip )` |
| Method | SetVisibility | — | `public void SetVisibility ( int index , bool visible )` |
| Method | UpdateControl | — | `public void UpdateControl ( int index , InCanvasControlData data )` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |