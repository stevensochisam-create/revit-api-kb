---
type: RevisionCloud
namespace: Autodesk.Revit.DB
version: 2026
members: 5
tags: [revit-api, class]
---

# RevisionCloud

`Autodesk.Revit.DB.RevisionCloud` · Revit 2026 · 5 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Create | — | `public static RevisionCloud Create ( Document document , View view , ElementId revisionId , IList < Curve > curves )` |
| Method | GetSheetIds | — | `public ISet < ElementId > GetSheetIds ()` |
| Method | GetSketchCurves | — | `public IList < Curve > GetSketchCurves ()` |
| Method | IsRevisionIssued | — | `public bool IsRevisionIssued ()` |
| Property | RevisionId | — | `public ElementId RevisionId { get ; set ; }` |