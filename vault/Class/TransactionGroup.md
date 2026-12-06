---
type: TransactionGroup
namespace: Autodesk.Revit.DB
version: 2026
members: 17
tags: [revit-api, class]
---

# TransactionGroup

`Autodesk.Revit.DB.TransactionGroup` · Revit 2026 · 17 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | TransactionGroup | — | `` |
| Constructor | TransactionGroup(Document) | — | `public TransactionGroup ( Document document )` |
| Constructor | TransactionGroup(Document, String) | — | `public TransactionGroup ( Document document , string transGroupName )` |
| Method | Assimilate | — | `public TransactionStatus Assimilate ()` |
| Method | Commit | — | `public TransactionStatus Commit ()` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetName | — | `public string GetName ()` |
| Method | GetStatus | — | `public TransactionStatus GetStatus ()` |
| Method | HasEnded | — | `public bool HasEnded ()` |
| Method | HasStarted | — | `public bool HasStarted ()` |
| Method | RollBack | — | `public TransactionStatus RollBack ()` |
| Method | SetName | — | `public void SetName ( string name )` |
| Method | Start | — | `` |
| Method | Start | — | `public TransactionStatus Start ()` |
| Method | Start(String) | — | `public TransactionStatus Start ( string transGroupName )` |
| Property | IsFailureHandlingForcedModal | — | `public bool IsFailureHandlingForcedModal { get ; set ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |