---
type: CurveByPointsUtils
namespace: Autodesk.Revit.DB
version: 2026
members: 12
tags: [revit-api, class]
---

# CurveByPointsUtils

`Autodesk.Revit.DB.CurveByPointsUtils` · Revit 2026 · 12 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AddCurvesToFaceRegion | — | `public static void AddCurvesToFaceRegion ( Document document , IList < ElementId > curveElemIds )` |
| Method | CreateArcThroughPoints | — | `public static CurveElement CreateArcThroughPoints ( Document document , ReferencePoint startPoint , ReferencePoint endPoint , ReferencePoint interiorPoint )` |
| Method | CreateRectangle | — | `public static void CreateRectangle ( Document document , ReferencePoint startPoint , ReferencePoint endPoint , CurveProjectionType projectionType , bool boundaryReferenceLines , bool boundaryCurvesFollowSurface , out ILi` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetFaceRegions | — | `public static IList < Reference > GetFaceRegions ( Document cda , Reference referenceOfFace )` |
| Method | GetHostFace | — | `public static Reference GetHostFace ( CurveElement curveElem )` |
| Method | GetProjectionType | — | `public static CurveProjectionType GetProjectionType ( CurveElement curveElem )` |
| Method | GetSketchOnSurface | — | `public static bool GetSketchOnSurface ( CurveElement curveElem )` |
| Method | SetProjectionType | — | `public static void SetProjectionType ( CurveElement curveElem , CurveProjectionType value )` |
| Method | SetSketchOnSurface | — | `public static void SetSketchOnSurface ( CurveElement curveElem , bool sketchOnSurface )` |
| Method | ValidateCurveElementIdArrayForFaceRegions | — | `public static bool ValidateCurveElementIdArrayForFaceRegions ( Document document , IList < ElementId > curveElemIds )` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |