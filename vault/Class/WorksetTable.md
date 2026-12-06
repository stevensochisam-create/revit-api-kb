---
type: WorksetTable
namespace: Autodesk.Revit.DB
version: 2026
members: 11
tags: [revit-api, class]
---

# WorksetTable

`Autodesk.Revit.DB.WorksetTable` · Revit 2026 · 11 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CanDeleteWorkset | — | `public static bool CanDeleteWorkset ( Document document , WorksetId worksetId , DeleteWorksetSettings deleteWorksetSettings )` |
| Method | DeleteWorkset | — | `public static void DeleteWorkset ( Document document , WorksetId worksetId , DeleteWorksetSettings deleteWorksetSettings )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetActiveWorksetId | — | `public WorksetId GetActiveWorksetId ()` |
| Method | GetWorkset | — | `` |
| Method | GetWorkset(Guid) | — | `public Workset GetWorkset ( Guid guid )` |
| Method | GetWorkset(WorksetId) | — | `public Workset GetWorkset ( WorksetId id )` |
| Method | IsWorksetNameUnique | — | `public static bool IsWorksetNameUnique ( Document aDoc , string name )` |
| Method | RenameWorkset | — | `public static void RenameWorkset ( Document aDoc , WorksetId worksetId , string name )` |
| Method | SetActiveWorksetId | — | `public void SetActiveWorksetId ( WorksetId worksetId )` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |