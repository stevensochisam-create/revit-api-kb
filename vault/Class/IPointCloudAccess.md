---
type: IPointCloudAccess
namespace: Autodesk.Revit.DB.PointClouds
version: 2026
members: 10
tags: [revit-api, class]
---

# IPointCloudAccess

`Autodesk.Revit.DB.PointClouds.IPointCloudAccess` · Revit 2026 · 10 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CreatePointSetIterator | — | `` |
| Method | CreatePointSetIterator(PointCloudFilter, Double, ElementId) | — | `IPointSetIterator CreatePointSetIterator ( PointCloudFilter rFilter , double density , ElementId viewId )` |
| Method | CreatePointSetIterator(PointCloudFilter, ElementId) | — | `IPointSetIterator CreatePointSetIterator ( PointCloudFilter rFilter , ElementId viewId )` |
| Method | Free | — | `void Free ()` |
| Method | GetColorEncoding | — | `PointCloudColorEncoding GetColorEncoding ()` |
| Method | GetExtent | — | `Outline GetExtent ()` |
| Method | GetName | — | `string GetName ()` |
| Method | GetOffset | — | `XYZ GetOffset ()` |
| Method | GetUnitsToFeetConversionFactor | — | `double GetUnitsToFeetConversionFactor ()` |
| Method | ReadPoints | — | `int ReadPoints ( PointCloudFilter rFilter , ElementId viewId , IntPtr buffer , int nBufferSize )` |