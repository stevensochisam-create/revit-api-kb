---
type: IFCGeometryInfo
namespace: Autodesk.Revit.DB.IFC
version: 2026
members: 12
tags: [revit-api, class]
---

# IFCGeometryInfo

`Autodesk.Revit.DB.IFC.IFCGeometryInfo` · Revit 2026 · 12 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CreateCurveGeometryInfo | — | `public static IFCGeometryInfo CreateCurveGeometryInfo ( ExporterIFC ExporterIFC , Transform lcs , XYZ projectionDir , bool planViewOnly )` |
| Method | CreateFaceGeometryInfo | — | `` |
| Method | CreateFaceGeometryInfo(Double) | — | `public static IFCGeometryInfo CreateFaceGeometryInfo ( double epsilon )` |
| Method | CreateFaceGeometryInfo(Double, Boolean) | — | `public static IFCGeometryInfo CreateFaceGeometryInfo ( double epsilon , bool isCoarse )` |
| Method | CreateFaceGeometryInfo(ExporterIFC, Plane, XYZ, Double, Boolean) | — | `public static IFCGeometryInfo CreateFaceGeometryInfo ( ExporterIFC ExporterIFC , Plane Plane , XYZ ProjDir , double epsilon , bool createRepresentations )` |
| Method | CreateSurfaceGeometryInfo | — | `public static IFCGeometryInfo CreateSurfaceGeometryInfo ( double epsilon )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetCurves | — | `public IList < IFCAnyHandle > GetCurves ()` |
| Method | GetFaces | — | `public IList < ICollection < IFCAnyHandle >> GetFaces ()` |
| Method | GetRepresentations | — | `public ICollection < IFCAnyHandle > GetRepresentations ()` |
| Method | GetSurfaces | — | `public ICollection < IFCAnyHandle > GetSurfaces ()` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |