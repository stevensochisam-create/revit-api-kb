---
type: Revision
namespace: Autodesk.Revit.DB
version: 2026
members: 14
tags: [revit-api, class]
---

# Revision

`Autodesk.Revit.DB.Revision` · Revit 2026 · 14 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CombineWithNext | — | `public static ISet < ElementId > CombineWithNext ( Document document , ElementId revisionId )` |
| Method | CombineWithPrevious | — | `public static ISet < ElementId > CombineWithPrevious ( Document document , ElementId revisionId )` |
| Method | Create | — | `public static Revision Create ( Document document )` |
| Method | GetAllRevisionIds | — | `public static IList < ElementId > GetAllRevisionIds ( Document document )` |
| Method | ReorderRevisionSequence | — | `public static void ReorderRevisionSequence ( Document document , IList < ElementId > newSequence )` |
| Property | Description | — | `public string Description { get ; set ; }` |
| Property | Issued | — | `public bool Issued { get ; set ; }` |
| Property | IssuedBy | — | `public string IssuedBy { get ; set ; }` |
| Property | IssuedTo | — | `public string IssuedTo { get ; set ; }` |
| Property | RevisionDate | — | `public string RevisionDate { get ; set ; }` |
| Property | RevisionNumber | — | `public string RevisionNumber { get ; }` |
| Property | RevisionNumberingSequenceId | — | `public ElementId RevisionNumberingSequenceId { get ; set ; }` |
| Property | SequenceNumber | — | `public int SequenceNumber { get ; }` |
| Property | Visibility | — | `public RevisionVisibility Visibility { get ; set ; }` |