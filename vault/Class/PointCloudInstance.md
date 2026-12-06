---
type: PointCloudInstance
namespace: Autodesk.Revit.DB
version: 2026
members: 11
tags: [revit-api, class]
---

# PointCloudInstance

`Autodesk.Revit.DB.PointCloudInstance` · Revit 2026 · 11 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | ContainsScan | — | `public bool ContainsScan ( string scanName )` |
| Method | Create | — | `public static PointCloudInstance Create ( Document document , ElementId typeId , Transform transform )` |
| Method | GetPoints | — | `public PointCollection GetPoints ( PointCloudFilter filter , double averageDistance , int numPoints )` |
| Method | GetRegions | — | `public IList < string > GetRegions ()` |
| Method | GetScanOrigin | — | `public XYZ GetScanOrigin ( string scanName )` |
| Method | GetScans | — | `public IList < string > GetScans ()` |
| Method | GetSelectionFilter | — | `public PointCloudFilter GetSelectionFilter ()` |
| Method | HasColor | — | `public bool HasColor ()` |
| Method | SetSelectionFilter | — | `public void SetSelectionFilter ( PointCloudFilter pFilter )` |
| Property | FilterAction | — | `public SelectionFilterAction FilterAction { get ; set ; }` |
| Property | SupportsOverrides | — | `public bool SupportsOverrides { get ; }` |