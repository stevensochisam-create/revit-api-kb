---
type: AdaptiveComponentFamilyUtils
namespace: Autodesk.Revit.DB
version: 2026
members: 14
tags: [revit-api, class]
---

# AdaptiveComponentFamilyUtils

`Autodesk.Revit.DB.AdaptiveComponentFamilyUtils` · Revit 2026 · 14 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | GetNumberOfAdaptivePoints | — | `public static int GetNumberOfAdaptivePoints ( Family family )` |
| Method | GetNumberOfPlacementPoints | — | `public static int GetNumberOfPlacementPoints ( Family family )` |
| Method | GetNumberOfShapeHandlePoints | — | `public static int GetNumberOfShapeHandlePoints ( Family family )` |
| Method | GetPlacementNumber | — | `public static int GetPlacementNumber ( Document doc , ElementId refPointId )` |
| Method | GetPointConstraintType | — | `public static AdaptivePointConstraintType GetPointConstraintType ( Document doc , ElementId refPointId )` |
| Method | GetPointOrientationType | — | `public static AdaptivePointOrientationType GetPointOrientationType ( Document doc , ElementId refPointId )` |
| Method | IsAdaptiveComponentFamily | — | `public static bool IsAdaptiveComponentFamily ( Family family )` |
| Method | IsAdaptivePlacementPoint | — | `public static bool IsAdaptivePlacementPoint ( Document doc , ElementId refPointId )` |
| Method | IsAdaptivePoint | — | `public static bool IsAdaptivePoint ( Document doc , ElementId refPointId )` |
| Method | IsAdaptiveShapeHandlePoint | — | `public static bool IsAdaptiveShapeHandlePoint ( Document doc , ElementId refPointId )` |
| Method | MakeAdaptivePoint | — | `public static void MakeAdaptivePoint ( Document doc , ElementId refPointId , AdaptivePointType type )` |
| Method | SetPlacementNumber | — | `public static void SetPlacementNumber ( Document doc , ElementId refPointId , int placementNumber )` |
| Method | SetPointConstraintType | — | `public static void SetPointConstraintType ( Document doc , ElementId refPointId , AdaptivePointConstraintType constraintType )` |
| Method | SetPointOrientationType | — | `public static void SetPointOrientationType ( Document doc , ElementId refPointId , AdaptivePointOrientationType orientationType )` |