---
type: PointCloudFilter
namespace: Autodesk.Revit.DB.PointClouds
version: 2026
members: 6
tags: [revit-api, class]
---

# PointCloudFilter

`Autodesk.Revit.DB.PointClouds.PointCloudFilter` · Revit 2026 · 6 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Clone | — | `public PointCloudFilter Clone ()` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | PrepareForCell | — | `public void PrepareForCell ( XYZ min , XYZ max , int numTests )` |
| Method | TestCell | — | `public int TestCell ( XYZ min , XYZ max )` |
| Method | TestPoint | — | `public virtual bool TestPoint ( CloudPoint point )` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |