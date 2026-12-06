---
type: ViewCropRegionShapeManager
namespace: Autodesk.Revit.DB
version: 2026
members: 26
tags: [revit-api, class]
---

# ViewCropRegionShapeManager

`Autodesk.Revit.DB.ViewCropRegionShapeManager` · Revit 2026 · 26 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetAnnotationCropShape | — | `public CurveLoop GetAnnotationCropShape ()` |
| Method | GetCropShape | — | `public IList < CurveLoop > GetCropShape ()` |
| Method | GetSplitRegionMaximum | — | `public double GetSplitRegionMaximum ( int regionIndex )` |
| Method | GetSplitRegionMinimum | — | `public double GetSplitRegionMinimum ( int regionIndex )` |
| Method | GetSplitRegionOffset | — | `public XYZ GetSplitRegionOffset ( int regionIndex )` |
| Method | IsCropRegionShapeValid | — | `public bool IsCropRegionShapeValid ( CurveLoop boundary )` |
| Method | RemoveCropRegionShape | — | `public void RemoveCropRegionShape ()` |
| Method | RemoveSplit | — | `public void RemoveSplit ()` |
| Method | RemoveSplitRegion | — | `public void RemoveSplitRegion ( int regionIndex )` |
| Method | SetCropShape | — | `public void SetCropShape ( CurveLoop boundary )` |
| Method | SplitRegionHorizontally | — | `public void SplitRegionHorizontally ( int regionIndex , double leftPart , double rightPart )` |
| Method | SplitRegionVertically | — | `public void SplitRegionVertically ( int regionIndex , double topPart , double bottomPart )` |
| Property | BottomAnnotationCropOffset | — | `public double BottomAnnotationCropOffset { get ; set ; }` |
| Property | CanBeSplit | — | `public bool CanBeSplit { get ; }` |
| Property | CanHaveAnnotationCrop | — | `public bool CanHaveAnnotationCrop { get ; }` |
| Property | CanHaveShape | — | `public bool CanHaveShape { get ; }` |
| Property | IsSplitHorizontally | — | `public bool IsSplitHorizontally { get ; }` |
| Property | IsSplitVertically | — | `public bool IsSplitVertically { get ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | LeftAnnotationCropOffset | — | `public double LeftAnnotationCropOffset { get ; set ; }` |
| Property | NumberOfSplitRegions | — | `public int NumberOfSplitRegions { get ; }` |
| Property | RightAnnotationCropOffset | — | `public double RightAnnotationCropOffset { get ; set ; }` |
| Property | ShapeSet | — | `public bool ShapeSet { get ; }` |
| Property | Split | — | `public bool Split { get ; }` |
| Property | TopAnnotationCropOffset | — | `public double TopAnnotationCropOffset { get ; set ; }` |