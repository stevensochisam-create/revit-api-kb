---
type: ConnectionValidationWarning
namespace: Autodesk.Revit.DB
version: 2026
members: 6
tags: [revit-api, class]
---

# ConnectionValidationWarning

`Autodesk.Revit.DB.ConnectionValidationWarning` · Revit 2026 · 6 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | ConnectionValidationWarning | — | `public ConnectionValidationWarning ( ConnectionResolution resolution , ConnectionWarning reason , ElementId part1 , ElementId part2 )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetParts | — | `public ISet < ElementId > GetParts ()` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | Reason | — | `public ConnectionWarning Reason { get ; }` |
| Property | Resolution | — | `public ConnectionResolution Resolution { get ; }` |