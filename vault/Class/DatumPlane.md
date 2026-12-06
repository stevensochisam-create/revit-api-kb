---
type: DatumPlane
namespace: Autodesk.Revit.DB
version: 2026
members: 17
tags: [revit-api, class]
---

# DatumPlane

`Autodesk.Revit.DB.DatumPlane` · Revit 2026 · 17 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AddLeader | — | `public Leader AddLeader ( DatumEnds datumEnd , View view )` |
| Method | CanBeVisibleInView | — | `public bool CanBeVisibleInView ( View view )` |
| Method | GetCurvesInView | — | `public IList < Curve > GetCurvesInView ( DatumExtentType extentMode , View view )` |
| Method | GetDatumExtentTypeInView | — | `public DatumExtentType GetDatumExtentTypeInView ( DatumEnds datumEnd , View view )` |
| Method | GetLeader | — | `public Leader GetLeader ( DatumEnds datumEnd , View view )` |
| Method | GetPropagationViews | — | `public ISet < ElementId > GetPropagationViews ( View view )` |
| Method | HasBubbleInView | — | `public bool HasBubbleInView ( DatumEnds datumEnd , View view )` |
| Method | HideBubbleInView | — | `public void HideBubbleInView ( DatumEnds datumEnd , View view )` |
| Method | IsBubbleVisibleInView | — | `public bool IsBubbleVisibleInView ( DatumEnds datumEnd , View view )` |
| Method | IsCurveValidInView | — | `public bool IsCurveValidInView ( DatumExtentType extentMode , View view , Curve curve )` |
| Method | IsLeaderValid | — | `public bool IsLeaderValid ( DatumEnds datumEnd , View view , Leader leader )` |
| Method | Maximize3DExtents | — | `public void Maximize3DExtents ()` |
| Method | PropagateToViews | — | `public void PropagateToViews ( View view , ISet < ElementId > parallelViews )` |
| Method | SetCurveInView | — | `public void SetCurveInView ( DatumExtentType extentMode , View view , Curve curve )` |
| Method | SetDatumExtentType | — | `public void SetDatumExtentType ( DatumEnds datumEnd , View view , DatumExtentType extentMode )` |
| Method | SetLeader | — | `public void SetLeader ( DatumEnds datumEnd , View view , Leader pLeader )` |
| Method | ShowBubbleInView | — | `public void ShowBubbleInView ( DatumEnds datumEnd , View view )` |