---
type: FilledRegion
namespace: Autodesk.Revit.DB
version: 2026
members: 12
tags: [revit-api, class]
---

# FilledRegion

`Autodesk.Revit.DB.FilledRegion` · Revit 2026 · 12 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Create | — | `` |
| Method | Create(Document, ElementId, ElementId, IList<CurveLoop>) | — | `public static FilledRegion Create ( Document document , ElementId typeId , ElementId viewId , IList < CurveLoop > boundaries )` |
| Method | Create(Document, ElementId, SketchPlane, IList<CurveLoop>) | — | `public static FilledRegion Create ( Document document , ElementId typeId , SketchPlane sketchPlane , IList < CurveLoop > boundaries )` |
| Method | CreateMaskingRegion | — | `` |
| Method | CreateMaskingRegion(Document, ElementId, IList<CurveLoop>) | — | `public static FilledRegion CreateMaskingRegion ( Document document , ElementId viewId , IList < CurveLoop > boundaries )` |
| Method | CreateMaskingRegion(Document, SketchPlane, IList<CurveLoop>) | — | `public static FilledRegion CreateMaskingRegion ( Document document , SketchPlane sketchPlane , IList < CurveLoop > boundaries )` |
| Method | GetBoundaries | — | `public IList < CurveLoop > GetBoundaries ()` |
| Method | GetValidLineStyleIdsForFilledRegion | — | `public static IList < ElementId > GetValidLineStyleIdsForFilledRegion ( Document document )` |
| Method | IsValidFilledRegionTypeId | — | `public static bool IsValidFilledRegionTypeId ( Document document , ElementId typeId )` |
| Method | IsValidLineStyleIdForFilledRegion | — | `public static bool IsValidLineStyleIdForFilledRegion ( Document document , ElementId lineStyleId )` |
| Method | SetLineStyleId | — | `public void SetLineStyleId ( ElementId lineStyleId )` |
| Property | IsMasking | — | `public bool IsMasking { get ; }` |