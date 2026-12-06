---
type: DirectShape
namespace: Autodesk.Revit.DB
version: 2026
members: 56
tags: [revit-api, class]
---

# DirectShape

`Autodesk.Revit.DB.DirectShape` · Revit 2026 · 56 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AddExternallyTaggedGeometry | — | `public void AddExternallyTaggedGeometry ( ExternallyTaggedGeometryObject externallyTaggedGeometry )` |
| Method | AddReferenceCurve | — | `` |
| Method | AddReferenceCurve(Curve) | — | `public void AddReferenceCurve ( Curve refCurve )` |
| Method | AddReferenceCurve(Curve, DirectShapeReferenceOptions) | — | `public void AddReferenceCurve ( Curve refCurve , DirectShapeReferenceOptions options )` |
| Method | AddReferencePlane | — | `` |
| Method | AddReferencePlane(Plane) | — | `public void AddReferencePlane ( Plane refPlane )` |
| Method | AddReferencePlane(Plane, BoundingBoxUV) | — | `public void AddReferencePlane ( Plane refPlane , BoundingBoxUV boundingBoxUV )` |
| Method | AddReferencePlane(Plane, BoundingBoxUV, DirectShapeReferenceOptions) | — | `public void AddReferencePlane ( Plane refPlane , BoundingBoxUV boundingBoxUV , DirectShapeReferenceOptions options )` |
| Method | AddReferencePlane(Plane, DirectShapeReferenceOptions) | — | `public void AddReferencePlane ( Plane refPlane , DirectShapeReferenceOptions options )` |
| Method | AddReferencePoint | — | `` |
| Method | AddReferencePoint(XYZ) | — | `public void AddReferencePoint ( XYZ refPoint )` |
| Method | AddReferencePoint(XYZ, DirectShapeReferenceOptions) | — | `public void AddReferencePoint ( XYZ refPoint , DirectShapeReferenceOptions options )` |
| Method | AppendShape | — | `` |
| Method | AppendShape(IList<GeometryObject>) | — | `public void AppendShape ( IList < GeometryObject > pGeomArr )` |
| Method | AppendShape(IList<GeometryObject>, DirectShapeTargetViewType) | — | `public void AppendShape ( IList < GeometryObject > pGeomArr , DirectShapeTargetViewType viewType )` |
| Method | AppendShape(ShapeBuilder) | — | `public void AppendShape ( ShapeBuilder ShapeBuilder )` |
| Method | AreOptionsValid | — | `public bool AreOptionsValid ( DirectShapeOptions options )` |
| Method | AreOptionsValidForTransientDirectShape | — | `public bool AreOptionsValidForTransientDirectShape ( DirectShapeOptions options )` |
| Method | AreValidDirectShapeReferenceOptions | — | `public bool AreValidDirectShapeReferenceOptions ( DirectShapeReferenceOptions options )` |
| Method | CanCreateParts | — | `public bool CanCreateParts ()` |
| Method | CreateElement | — | `public static DirectShape CreateElement ( Document document , ElementId categoryId )` |
| Method | CreateElementInstance | — | `public static DirectShape CreateElementInstance ( Document document , ElementId typeId , ElementId categoryId , string definitionId , Transform trf )` |
| Method | CreateGeometryInstance | — | `public static IList < GeometryObject > CreateGeometryInstance ( Document document , string definition_id , Transform trf )` |
| Method | GetExternallyTaggedGeometry | — | `public ExternallyTaggedGeometryObject GetExternallyTaggedGeometry ( ExternalGeometryId externalId )` |
| Method | GetExternallyTaggedReference | — | `public Reference GetExternallyTaggedReference ( ExternalGeometryId externalId )` |
| Method | GetOptions | — | `public DirectShapeOptions GetOptions ()` |
| Method | HasExternalGeometry | — | `public bool HasExternalGeometry ( ExternalGeometryId externalId )` |
| Method | HasExternallyTaggedReference | — | `public bool HasExternallyTaggedReference ( ExternalGeometryId externalId )` |
| Method | IsSupportedDocument | — | `public static bool IsSupportedDocument ( Document document )` |
| Method | IsValidCategoryId | — | `public static bool IsValidCategoryId ( ElementId categoryId , Document doc )` |
| Method | IsValidGeometry | — | `public bool IsValidGeometry ( Solid Geom )` |
| Method | IsValidReferenceCurve | — | `public static bool IsValidReferenceCurve ( Curve curve )` |
| Method | IsValidReferencePlaneBoundingBoxUV | — | `public static bool IsValidReferencePlaneBoundingBoxUV ( BoundingBoxUV boundingBoxUV )` |
| Method | IsValidShape | — | `` |
| Method | IsValidShape(ExternallyTaggedGeometryObject) | — | `public bool IsValidShape ( ExternallyTaggedGeometryObject externallyTaggedGeometry )` |
| Method | IsValidShape(IList<GeometryObject>) | — | `public bool IsValidShape ( IList < GeometryObject > shape )` |
| Method | IsValidShape(IList<GeometryObject>, DirectShapeTargetViewType) | — | `public bool IsValidShape ( IList < GeometryObject > shape , DirectShapeTargetViewType viewType )` |
| Method | IsValidTypeId | — | `public bool IsValidTypeId ( ElementId typeId )` |
| Method | IsValidUsage | — | `public bool IsValidUsage ( ExternallyTaggedGeometryObject externallyTaggedGeometry )` |
| Method | RemoveAllReferenceObjects | — | `public void RemoveAllReferenceObjects ()` |
| Method | RemoveExternallyTaggedGeometry | — | `public void RemoveExternallyTaggedGeometry ( ExternalGeometryId externalId )` |
| Method | RemoveReferenceObject | — | `` |
| Method | RemoveReferenceObject(ExternalGeometryId) | — | `public void RemoveReferenceObject ( ExternalGeometryId externalId )` |
| Method | RemoveReferenceObject(String) | — | `public void RemoveReferenceObject ( string refName )` |
| Method | ResetExternallyTaggedGeometry | — | `public void ResetExternallyTaggedGeometry ()` |
| Method | SetName | — | `public void SetName ( string name )` |
| Method | SetOptions | — | `public void SetOptions ( DirectShapeOptions options )` |
| Method | SetShape | — | `` |
| Method | SetShape(IList<GeometryObject>) | — | `public void SetShape ( IList < GeometryObject > pGeomArr )` |
| Method | SetShape(IList<GeometryObject>, DirectShapeTargetViewType) | — | `public void SetShape ( IList < GeometryObject > pGeomArr , DirectShapeTargetViewType viewType )` |
| Method | SetShape(ShapeBuilder) | — | `public void SetShape ( ShapeBuilder pBuilder )` |
| Method | SetTypeId | — | `public void SetTypeId ( ElementId typeId )` |
| Method | UpdateExternallyTaggedGeometry | — | `public void UpdateExternallyTaggedGeometry ( ExternallyTaggedGeometryObject externallyTaggedGeometry )` |
| Property | ApplicationDataId | — | `public string ApplicationDataId { get ; set ; }` |
| Property | ApplicationId | — | `public string ApplicationId { get ; set ; }` |
| Property | TypeId | — | `public ElementId TypeId { get ; }` |