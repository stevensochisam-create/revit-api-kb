---
type: ViewShapeBuilder
namespace: Autodesk.Revit.DB
version: 2026
members: 12
tags: [revit-api, class]
---

# ViewShapeBuilder

`Autodesk.Revit.DB.ViewShapeBuilder` · Revit 2026 · 12 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | ViewShapeBuilder | — | `` |
| Constructor | ViewShapeBuilder | — | `public ViewShapeBuilder ()` |
| Constructor | ViewShapeBuilder(DirectShapeTargetViewType) | — | `public ViewShapeBuilder ( DirectShapeTargetViewType targetViewType )` |
| Method | AddCurve | — | `public void AddCurve ( Curve GCurve )` |
| Method | Reset | — | `public void Reset ()` |
| Method | ValidateCurve | — | `` |
| Method | ValidateCurve(Curve) | — | `public bool ValidateCurve ( Curve GCurve )` |
| Method | ValidateCurve(Curve, DirectShapeTargetViewType) | — | `public static bool ValidateCurve ( Curve GCurve , DirectShapeTargetViewType targetViewType )` |
| Method | ValidateShape | — | `public static bool ValidateShape ( IList < GeometryObject > shape , DirectShapeTargetViewType targetViewType )` |
| Method | ValidateViewType | — | `public static bool ValidateViewType ( DirectShapeTargetViewType targetViewType )` |
| Property | ViewNormal | — | `public XYZ ViewNormal { get ; set ; }` |
| Property | ViewType | — | `public DirectShapeTargetViewType ViewType { get ; set ; }` |