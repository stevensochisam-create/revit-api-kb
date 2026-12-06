---
type: ExporterIFCUtils
namespace: Autodesk.Revit.DB.IFC
version: 2026
members: 60
tags: [revit-api, class]
---

# ExporterIFCUtils

`Autodesk.Revit.DB.IFC.ExporterIFCUtils` · Revit 2026 · 60 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AddClippingsToBaseExtrusion | — | `public static IFCAnyHandle AddClippingsToBaseExtrusion ( ExporterIFC exporterIFC , Wall wall , XYZ setterOffset , IFCRange range , IFCRange zSpan , IFCAnyHandle baseBodyItemHandle , out IList < IFCExtrusionData > pCutPai` |
| Method | AddValueString | — | `public static void AddValueString ( Element element , ElementId builtInParameter , string propertyValue )` |
| Method | AreSolidsEqual | — | `public static bool AreSolidsEqual ( Solid first , Solid second , out Transform trf )` |
| Method | CanExportWallGeometryAsExtrusion | — | `public static bool CanExportWallGeometryAsExtrusion ( Element element , IFCRange range , Curve curve )` |
| Method | CollectGeometryInfo | — | `` |
| Method | CollectGeometryInfo(ExporterIFC, IFCGeometryInfo, GeometryObject, XYZ, Boolean) | — | `public static void CollectGeometryInfo ( ExporterIFC exporterIFC , IFCGeometryInfo geometryInfo , GeometryObject gNode , XYZ offset , bool forceVisible )` |
| Method | CollectGeometryInfo(ExporterIFC, IFCGeometryInfo, GeometryObject, XYZ, Boolean, Transform) | — | `public static void CollectGeometryInfo ( ExporterIFC exporterIFC , IFCGeometryInfo geometryInfo , GeometryObject gNode , XYZ offset , bool forceVisible , Transform transform )` |
| Method | ComputeAreaOfCurveLoops | — | `public static double ComputeAreaOfCurveLoops ( IList < CurveLoop > curveLoops )` |
| Method | ComputeRoofProjectedArea | — | `public static double ComputeRoofProjectedArea ( Element pElem )` |
| Method | ComputeSubcomponents | — | `public static IList < HostObjectSubcomponentInfo > ComputeSubcomponents ( HostObject roofOrFloor )` |
| Method | CreateAlternateGUID | — | `public static string CreateAlternateGUID ( Element pElement )` |
| Method | CreateGUID | — | `public static string CreateGUID ()` |
| Method | CreateProjectLevelGUID | — | `public static string CreateProjectLevelGUID ( Document document , IFCProjectLevelGUIDType guidType )` |
| Method | CreateSubElementGUID | — | `public static string CreateSubElementGUID ( Element pElement , int subElementIndex )` |
| Method | EndExportInternal | — | `public static void EndExportInternal ( ExporterIFC exporterIFC )` |
| Method | ExportExtrudedSlabOpenings | — | `public static void ExportExtrudedSlabOpenings ( ExporterIFC exporterIFC , Element pElem , IFCLevelInfo levelInfo , IFCAnyHandle localPlacementAny , IList < IFCAnyHandle > elementSlabAnyArr , IList < IList < CurveLoop >> ` |
| Method | ExportSlabAsExtrusion | — | `public static bool ExportSlabAsExtrusion ( ExporterIFC exporterIFC , Element pCeilingAndFloor , GeometryElement pGRep , IFCTransformSetter pTmpTrfSetter , IFCAnyHandle localPlacement , out IList < IFCAnyHandle > localPla` |
| Method | GetAttachedColumns | — | `public static IList < FamilyInstance > GetAttachedColumns ( Wall pWallElem )` |
| Method | GetConnectedWalls | — | `public static IList < IFCConnectedWallData > GetConnectedWalls ( Wall pWallElem , IFCConnectedWallDataLocation locaction )` |
| Method | GetDoor2DArcsFromFamily | — | `public static IList < Arc > GetDoor2DArcsFromFamily ( Family pFam )` |
| Method | GetElevationProfile | — | `public static IList < CurveLoop > GetElevationProfile ( Wall pVWall )` |
| Method | GetGeometryFromInplaceWall | — | `public static GeometryElement GetGeometryFromInplaceWall ( FamilyInstance pFamInstWallElem )` |
| Method | GetGlobal2DDirectionHandles | — | `public static IList < IFCAnyHandle > GetGlobal2DDirectionHandles ( bool positive )` |
| Method | GetGlobal2DOriginHandle | — | `public static IFCAnyHandle GetGlobal2DOriginHandle ()` |
| Method | GetGlobal3DDirectionHandles | — | `public static IList < IFCAnyHandle > GetGlobal3DDirectionHandles ( bool positive )` |
| Method | GetGlobal3DOriginHandle | — | `public static IFCAnyHandle GetGlobal3DOriginHandle ()` |
| Method | GetInstanceCutoutFromWall | — | `public static CurveLoop GetInstanceCutoutFromWall ( Document pADoc , Wall pVWall , FamilyInstance pFamInst , out XYZ pCutDir )` |
| Method | GetLegacyCurtainSubElements | — | `public static ICollection < ElementId > GetLegacyCurtainSubElements ( Element element )` |
| Method | GetLegacyStairOrRampComponents | — | `public static IFCLegacyStairOrRamp GetLegacyStairOrRampComponents ( ExporterIFC exporterIFC , Element element )` |
| Method | GetLegacyStairsProperties | — | `public static void GetLegacyStairsProperties ( ExporterIFC exporterIFC , Element pElement , out int pNumRisers , out int pNumTreads , out double pRiserHeight , out double pTreadLength , out double pMinTreadLength , out d` |
| Method | GetLevelIdByHeight | — | `public static ElementId GetLevelIdByHeight ( ExporterIFC exporterIFC , Element elem )` |
| Method | GetLoopsFromTopBottomFace | — | `public static IList < CurveLoop > GetLoopsFromTopBottomFace ( ExporterIFC exporterIFC , Wall wall )` |
| Method | GetMinSymbolHeight | — | `public static double GetMinSymbolHeight ( FamilySymbol symbol )` |
| Method | GetMinSymbolWidth | — | `public static double GetMinSymbolWidth ( FamilySymbol symbol )` |
| Method | GetNumBuildingStoreys | — | `[ ObsoleteAttribute ("This is deprecated in Revit 2026. Use ExporterCacheManager.LevelInfoCache.LevelsById.Count instead.")] public static int GetNumBuildingStoreys ( ExporterIFC exporterIFC )` |
| Method | GetOpeningData | — | `public static IList < IFCOpeningData > GetOpeningData ( ExporterIFC exporterIFC , Element element , Transform lcs , IFCRange range )` |
| Method | GetOriginalSymbol | — | `public static FamilySymbol GetOriginalSymbol ( FamilyInstance familyInstance )` |
| Method | GetRelativeLocalPlacementOffsetTransform | — | `public static Transform GetRelativeLocalPlacementOffsetTransform ( IFCAnyHandle originalPlacement , IFCAnyHandle relativePlacement )` |
| Method | GetRoofComponents | — | `public static RoofComponents GetRoofComponents ( ExporterIFC exporterIFC , RoofBase roof )` |
| Method | GetRoomBoundaryAsCurveLoopArray | — | `public static IList < CurveLoop > GetRoomBoundaryAsCurveLoopArray ( SpatialElement spatialElement , SpatialElementBoundaryOptions options , bool cleanCurves )` |
| Method | GetTransformForDoorOrWindow | — | `public static Transform GetTransformForDoorOrWindow ( FamilyInstance familyInstance , FamilySymbol familySymbol , bool flippedX , bool flippedY )` |
| Method | GetUnscaledTransform | — | `public static Transform GetUnscaledTransform ( ExporterIFC exporterIFC , IFCAnyHandle placement )` |
| Method | GetUnscaledTransformWithoutFixOfDirection | — | `public static Transform GetUnscaledTransformWithoutFixOfDirection ( ExporterIFC exporterIFC , IFCAnyHandle placement )` |
| Method | GetWallBaseOffset | — | `public static double GetWallBaseOffset ( Wall wall )` |
| Method | GetWallTrimmedCurve | — | `public static Curve GetWallTrimmedCurve ( Wall pVWall )` |
| Method | HasElevationProfile | — | `public static bool HasElevationProfile ( Wall pVWall )` |
| Method | IsCurveFromOtherElementSketch | — | `public static bool IsCurveFromOtherElementSketch ( CurveElement curveElement )` |
| Method | IsCurveLoopConvexWithOpenings | — | `public static bool IsCurveLoopConvexWithOpenings ( CurveLoop inputCurveLoop , Wall wall , IFCRange range , out bool loopIsDegenerate )` |
| Method | IsWallBaseRectangular | — | `public static bool IsWallBaseRectangular ( Wall wall , Curve curve )` |
| Method | IsWallCompletelyClipped | — | `public static bool IsWallCompletelyClipped ( Wall pVWall , ExporterIFC exporterIFC , IFCRange range )` |
| Method | IsWallJoinedToTop | — | `public static bool IsWallJoinedToTop ( Wall wall )` |
| Method | SetGlobal2DDirectionHandles | — | `public static void SetGlobal2DDirectionHandles ( bool positive , IFCAnyHandle xDir , IFCAnyHandle yDir )` |
| Method | SetGlobal2DOriginHandle | — | `public static void SetGlobal2DOriginHandle ( IFCAnyHandle origin )` |
| Method | SetGlobal3DDirectionHandles | — | `public static void SetGlobal3DDirectionHandles ( bool positive , IFCAnyHandle xDir , IFCAnyHandle yDir , IFCAnyHandle zDir )` |
| Method | SetGlobal3DOriginHandle | — | `public static void SetGlobal3DOriginHandle ( IFCAnyHandle origin )` |
| Method | SortCurveLoops | — | `public static IList < IList < CurveLoop >> SortCurveLoops ( IList < CurveLoop > loops )` |
| Method | TransformAndScalePoint | — | `public static XYZ TransformAndScalePoint ( ExporterIFC exporterIFC , XYZ origPt )` |
| Method | TransformAndScaleVector | — | `public static XYZ TransformAndScaleVector ( ExporterIFC exporterIFC , XYZ origVector )` |
| Method | UsesInstanceGeometry | — | `public static bool UsesInstanceGeometry ( FamilyInstance familyInstance )` |
| Method | ValidateCurveLoops | — | `public static IList < CurveLoop > ValidateCurveLoops ( IList < CurveLoop > curveLoops , XYZ extrDirVec )` |