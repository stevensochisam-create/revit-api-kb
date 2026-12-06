---
type: CableTray
namespace: Autodesk.Revit.DB.Electrical
version: 2026
members: 6
tags: [revit-api, class]
---

# CableTray

`Autodesk.Revit.DB.Electrical.CableTray` · Revit 2026 · 6 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Create | — | `public static CableTray Create ( Document document , ElementId cabletrayType , XYZ startPoint , XYZ endPoint , ElementId levelId )` |
| Method | GetShapeType | — | `public CableTrayShape GetShapeType ()` |
| Method | IsValidCableTrayType | — | `public static bool IsValidCableTrayType ( Document document , ElementId cabletrayType )` |
| Method | IsValidRungSpace | — | `public bool IsValidRungSpace ( double rungSpace )` |
| Property | CurveNormal | — | `public XYZ CurveNormal { get ; set ; }` |
| Property | RungSpace | — | `public double RungSpace { get ; set ; }` |