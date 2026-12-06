---
type: AssemblyViewUtils
namespace: Autodesk.Revit.DB
version: 2026
members: 17
tags: [revit-api, class]
---

# AssemblyViewUtils

`Autodesk.Revit.DB.AssemblyViewUtils` · Revit 2026 · 17 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AcquireAssemblyViews | — | `public static void AcquireAssemblyViews ( Document document , ElementId sourceAssemblyInstanceId , ElementId targetAssemblyInstanceId )` |
| Method | Create3DOrthographic | — | `` |
| Method | Create3DOrthographic(Document, ElementId) | — | `public static View3D Create3DOrthographic ( Document document , ElementId assemblyInstanceId )` |
| Method | Create3DOrthographic(Document, ElementId, ElementId, Boolean) | — | `public static View3D Create3DOrthographic ( Document document , ElementId assemblyInstanceId , ElementId viewTemplateId , bool isAssigned )` |
| Method | CreateDetailSection | — | `` |
| Method | CreateDetailSection(Document, ElementId, AssemblyDetailViewOrientation) | — | `public static ViewSection CreateDetailSection ( Document document , ElementId assemblyInstanceId , AssemblyDetailViewOrientation direction )` |
| Method | CreateDetailSection(Document, ElementId, AssemblyDetailViewOrientation, ElementId, Boolean) | — | `public static ViewSection CreateDetailSection ( Document document , ElementId assemblyInstanceId , AssemblyDetailViewOrientation direction , ElementId viewTemplateId , bool isAssigned )` |
| Method | CreateMaterialTakeoff | — | `` |
| Method | CreateMaterialTakeoff(Document, ElementId) | — | `public static ViewSchedule CreateMaterialTakeoff ( Document document , ElementId assemblyInstanceId )` |
| Method | CreateMaterialTakeoff(Document, ElementId, ElementId, Boolean) | — | `public static ViewSchedule CreateMaterialTakeoff ( Document document , ElementId assemblyInstanceId , ElementId viewTemplateId , bool isAssigned )` |
| Method | CreatePartList | — | `` |
| Method | CreatePartList(Document, ElementId) | — | `public static ViewSchedule CreatePartList ( Document document , ElementId assemblyInstanceId )` |
| Method | CreatePartList(Document, ElementId, ElementId, Boolean) | — | `public static ViewSchedule CreatePartList ( Document document , ElementId assemblyInstanceId , ElementId viewTemplateId , bool isAssigned )` |
| Method | CreateSheet | — | `public static ViewSheet CreateSheet ( Document document , ElementId assemblyInstanceId , ElementId titleBlockId )` |
| Method | CreateSingleCategorySchedule | — | `` |
| Method | CreateSingleCategorySchedule(Document, ElementId, ElementId) | — | `public static ViewSchedule CreateSingleCategorySchedule ( Document document , ElementId assemblyInstanceId , ElementId scheduleCategoryId )` |
| Method | CreateSingleCategorySchedule(Document, ElementId, ElementId, ElementId, Boolean) | — | `public static ViewSchedule CreateSingleCategorySchedule ( Document document , ElementId assemblyInstanceId , ElementId scheduleCategoryId , ElementId viewTemplateId , bool isAssigned )` |