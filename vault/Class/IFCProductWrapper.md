---
type: IFCProductWrapper
namespace: Autodesk.Revit.DB.IFC
version: 2026
members: 17
tags: [revit-api, class]
---

# IFCProductWrapper

`Autodesk.Revit.DB.IFC.IFCProductWrapper` · Revit 2026 · 17 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AddAnnotation | — | `public void AddAnnotation ( IFCAnyHandle annoHnd , IFCLevelInfo levelInfo , bool relateToLevel )` |
| Method | AddBuilding | — | `public void AddBuilding ( IFCAnyHandle buildingHandle )` |
| Method | AddElement | — | `public void AddElement ( IFCAnyHandle elementHandle , IFCLevelInfo pLevelInfo , IFCExtrusionCreationData params , bool relateToLevel )` |
| Method | AddFinishMaterial | — | `public void AddFinishMaterial ( IFCAnyHandle material )` |
| Method | AddSite | — | `public void AddSite ( IFCAnyHandle siteHandle )` |
| Method | AddSpace | — | `public void AddSpace ( IFCAnyHandle spaceHandle , IFCLevelInfo pLevelInfo , IFCExtrusionCreationData pParams , bool relateToLevel )` |
| Method | ClearFinishMaterials | — | `public void ClearFinishMaterials ()` |
| Method | Create | — | `` |
| Method | Create(ExporterIFC, Boolean) | — | `public static IFCProductWrapper Create ( ExporterIFC ExporterIFC , bool allowRelateToLevel )` |
| Method | Create(IFCProductWrapper) | — | `public static IFCProductWrapper Create ( IFCProductWrapper pProductWrapper )` |
| Method | Create(IFCProductWrapper, Boolean) | — | `public static IFCProductWrapper Create ( IFCProductWrapper pProductWrapper , bool allowRelateToLevel )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | FindExtrusionCreationParameters | — | `public IFCExtrusionCreationData FindExtrusionCreationParameters ( IFCAnyHandle elementHandle )` |
| Method | GetAllObjects | — | `public ICollection < IFCAnyHandle > GetAllObjects ()` |
| Method | GetAnElement | — | `public IFCAnyHandle GetAnElement ()` |
| Property | Count | — | `public int Count { get ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |