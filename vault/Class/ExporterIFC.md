---
type: ExporterIFC
namespace: Autodesk.Revit.DB.IFC
version: 2026
members: 38
tags: [revit-api, class]
---

# ExporterIFC

`Autodesk.Revit.DB.IFC.ExporterIFC` · Revit 2026 · 38 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AddBuildingStorey | — | `[ ObsoleteAttribute ("This is deprecated in Revit 2026. Use ExporterCacheManager.LevelInfoCache.LevelsById instead.")] public void AddBuildingStorey ( ElementId id , IFCLevelInfo levelInfo )` |
| Method | ClearFaceWithElementHandleMap | — | `public void ClearFaceWithElementHandleMap ()` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | FindSpaceBoundingElementHandle | — | `public IFCAnyHandle FindSpaceBoundingElementHandle ( ElementId id , ElementId levelId )` |
| Method | Get3DContextHandle | — | `public IFCAnyHandle Get3DContextHandle ( string subContextName )` |
| Method | GetDoorWindowOpeningHandle | — | `public IFCAnyHandle GetDoorWindowOpeningHandle ( ElementId familyInstanceId )` |
| Method | GetFamilyInstanceAssemblyOffset | — | `public XYZ GetFamilyInstanceAssemblyOffset ( FamilyInstance familyInstance )` |
| Method | GetFamilyName | — | `public string GetFamilyName ()` |
| Method | GetFile | — | `public IFCFile GetFile ()` |
| Method | GetHostObjects | — | `public IList < IDictionary < ElementId , IFCAnyHandle >> GetHostObjects ()` |
| Method | GetLayerNameForPresentationLayer | — | `public string GetLayerNameForPresentationLayer ( Element pElement , ElementId categoryId )` |
| Method | GetLevelInfo | — | `[ ObsoleteAttribute ("This is deprecated in Revit 2026. Use ExporterCacheManager.LevelInfoCache.LevelsById instead.")] public IFCLevelInfo GetLevelInfo ( ElementId levelId )` |
| Method | GetLevelInfos | — | `[ ObsoleteAttribute ("This is deprecated in Revit 2026. Use ExporterCacheManager.LevelInfoCache.LevelsById instead.")] public IDictionary < ElementId , IFCLevelInfo > GetLevelInfos ()` |
| Method | GetMaterialIdForCurrentExportState | — | `public ElementId GetMaterialIdForCurrentExportState ()` |
| Method | GetOptions | — | `public IDictionary < string , string > GetOptions ()` |
| Method | GetOrCreateFillPattern | — | `public IFCAnyHandle GetOrCreateFillPattern ( ElementId fillPatternId , Color color , double planScale )` |
| Method | GetPresentationLayerAssignments | — | `public IDictionary < string , IList < IFCAnyHandle >> GetPresentationLayerAssignments ()` |
| Method | GetRelatedElements | — | `public ICollection < IFCAnyHandle > GetRelatedElements ()` |
| Method | GetRelatedProducts | — | `public ICollection < IFCAnyHandle > GetRelatedProducts ()` |
| Method | PopExportState | — | `public void PopExportState ()` |
| Method | PopTransform | — | `public void PopTransform ()` |
| Method | PushExportState | — | `public void PushExportState ( Element Elem , GeometryElement GRep )` |
| Method | PushTransform | — | `public void PushTransform ( Transform trf )` |
| Method | RegisterDoorWindowForUncreatedOpening | — | `public void RegisterDoorWindowForUncreatedOpening ( ElementId familyInstanceId , IFCAnyHandle instanceHandle )` |
| Method | RegisterFaceWithElementHandle | — | `public void RegisterFaceWithElementHandle ( Face face , IFCAnyHandle elemHandle )` |
| Method | RegisterSpaceBoundingElementHandle | — | `public void RegisterSpaceBoundingElementHandle ( IFCAnyHandle instanceHandle , ElementId id , ElementId levelId )` |
| Method | RemoveBuildingStorey | — | `[ ObsoleteAttribute ("This is deprecated in Revit 2026. Use ExporterCacheManager.LevelInfoCache.LevelsById instead.")] public void RemoveBuildingStorey ( ElementId id )` |
| Method | Set3DContextHandle | — | `public void Set3DContextHandle ( IFCAnyHandle contextHandle , string subContextName )` |
| Method | SetCurrentExportedDocument | — | `public void SetCurrentExportedDocument ( Document pDocument )` |
| Method | SetFile | — | `public void SetFile ( IFCFile file )` |
| Method | SetMaterialIdForCurrentExportState | — | `public void SetMaterialIdForCurrentExportState ( ElementId elementId )` |
| Method | SetOwnerHistoryHandle | — | `public void SetOwnerHistoryHandle ( IFCAnyHandle ownerHistory )` |
| Property | ExportBaseQuantities | — | `public bool ExportBaseQuantities { get ; }` |
| Property | FileName | — | `public string FileName { get ; }` |
| Property | FileVersion | — | `public IFCVersion FileVersion { get ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | SpaceBoundaryLevel | — | `public int SpaceBoundaryLevel { get ; }` |
| Property | WallAndColumnSplitting | — | `public bool WallAndColumnSplitting { get ; }` |