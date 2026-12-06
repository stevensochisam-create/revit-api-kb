---
type: DirectShapeType
namespace: Autodesk.Revit.DB
version: 2026
members: 49
tags: [revit-api, class]
---

# DirectShapeType

`Autodesk.Revit.DB.DirectShapeType` · Revit 2026 · 49 members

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
| Method | AreOptionsValid | — | `public bool AreOptionsValid ( DirectShapeTypeOptions options )` |
| Method | AreValidDirectShapeReferenceOptions | — | `public bool AreValidDirectShapeReferenceOptions ( DirectShapeReferenceOptions options )` |
| Method | CanChangeFamilyName | — | `public bool CanChangeFamilyName ()` |
| Method | CanCreateParts | — | `public bool CanCreateParts ()` |
| Method | Create | — | `` |
| Method | Create(Document, String, ElementId) | — | `public static DirectShapeType Create ( Document document , string name , ElementId categoryId )` |
| Method | Create(Document, String, ElementId, DirectShapeTypeOptions) | — | `public static DirectShapeType Create ( Document document , string name , ElementId categoryId , DirectShapeTypeOptions options )` |
| Method | GetExternallyTaggedGeometry | — | `public ExternallyTaggedGeometryObject GetExternallyTaggedGeometry ( ExternalGeometryId externalId )` |
| Method | GetExternallyTaggedReference | — | `public Reference GetExternallyTaggedReference ( ExternalGeometryId externalId )` |
| Method | GetOptions | — | `public DirectShapeTypeOptions GetOptions ()` |
| Method | HasExternalGeometry | — | `public bool HasExternalGeometry ( ExternalGeometryId externalId )` |
| Method | HasExternallyTaggedReference | — | `public bool HasExternallyTaggedReference ( ExternalGeometryId externalId )` |
| Method | IsValidReferenceCurve | — | `public static bool IsValidReferenceCurve ( Curve curve )` |
| Method | IsValidReferencePlaneBoundingBoxUV | — | `public static bool IsValidReferencePlaneBoundingBoxUV ( BoundingBoxUV boundingBoxUV )` |
| Method | IsValidShape | — | `` |
| Method | IsValidShape(ExternallyTaggedGeometryObject) | — | `public bool IsValidShape ( ExternallyTaggedGeometryObject externallyTaggedGeometry )` |
| Method | IsValidShape(IList<GeometryObject>) | — | `public bool IsValidShape ( IList < GeometryObject > shape )` |
| Method | IsValidShape(IList<GeometryObject>, DirectShapeTargetViewType) | — | `public bool IsValidShape ( IList < GeometryObject > shape , DirectShapeTargetViewType viewType )` |
| Method | IsValidUsage | — | `public bool IsValidUsage ( ExternallyTaggedGeometryObject externallyTaggedGeometry )` |
| Method | RemoveAllReferenceObjects | — | `public void RemoveAllReferenceObjects ()` |
| Method | RemoveExternallyTaggedGeometry | — | `public void RemoveExternallyTaggedGeometry ( ExternalGeometryId externalId )` |
| Method | RemoveReferenceObject | — | `` |
| Method | RemoveReferenceObject(ExternalGeometryId) | — | `public void RemoveReferenceObject ( ExternalGeometryId externalId )` |
| Method | RemoveReferenceObject(String) | — | `public void RemoveReferenceObject ( string refName )` |
| Method | ResetExternallyTaggedGeometry | — | `public void ResetExternallyTaggedGeometry ()` |
| Method | SetFamilyName | — | `public void SetFamilyName ( string name )` |
| Method | SetOptions | — | `public void SetOptions ( DirectShapeTypeOptions options )` |
| Method | SetShape | — | `` |
| Method | SetShape(IList<GeometryObject>) | — | `public void SetShape ( IList < GeometryObject > pGeomArr )` |
| Method | SetShape(IList<GeometryObject>, DirectShapeTargetViewType) | — | `public void SetShape ( IList < GeometryObject > pGeomArr , DirectShapeTargetViewType viewType )` |
| Method | SetShape(ShapeBuilder) | — | `public void SetShape ( ShapeBuilder pBuilder )` |
| Method | UpdateExternallyTaggedGeometry | — | `public void UpdateExternallyTaggedGeometry ( ExternallyTaggedGeometryObject externallyTaggedGeometry )` |
| Property | UserAssignability | — | `public DirectShapeTypeUserAssignability UserAssignability { get ; set ; }` |