---
type: SubTransaction
namespace: Autodesk.Revit.DB
version: 2026
members: 9
tags: [revit-api, class]
---

# SubTransaction

`Autodesk.Revit.DB.SubTransaction` · Revit 2026 · 9 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | SubTransaction | — | `public SubTransaction ( Document document )` |
| Method | Commit | — | `public TransactionStatus Commit ()` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetStatus | — | `public TransactionStatus GetStatus ()` |
| Method | HasEnded | — | `public bool HasEnded ()` |
| Method | HasStarted | — | `public bool HasStarted ()` |
| Method | RollBack | — | `public TransactionStatus RollBack ()` |
| Method | Start | — | `public TransactionStatus Start ()` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |