---
type: BRepBuilder
namespace: Autodesk.Revit.DB
version: 2026
members: 22
tags: [revit-api, class]
---

# BRepBuilder

`Autodesk.Revit.DB.BRepBuilder` · Revit 2026 · 22 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | BRepBuilder | — | `public BRepBuilder ( BRepType geomType )` |
| Method | AddCoEdge | — | `public BRepBuilderGeometryId AddCoEdge ( BRepBuilderGeometryId loopId , BRepBuilderGeometryId edgeId , bool bCoEdgeIsReversed )` |
| Method | AddEdge | — | `public BRepBuilderGeometryId AddEdge ( BRepBuilderEdgeGeometry edgeGeom )` |
| Method | AddFace | — | `public BRepBuilderGeometryId AddFace ( BRepBuilderSurfaceGeometry surfaceGeom , bool bFaceIsReversed )` |
| Method | AddLoop | — | `public BRepBuilderGeometryId AddLoop ( BRepBuilderGeometryId faceId )` |
| Method | AllowRemovalOfProblematicFaces | — | `public void AllowRemovalOfProblematicFaces ()` |
| Method | CanAddGeometry | — | `public bool CanAddGeometry ()` |
| Method | Finish | — | `public BRepBuilderOutcome Finish ()` |
| Method | FinishFace | — | `public void FinishFace ( BRepBuilderGeometryId faceId )` |
| Method | FinishLoop | — | `public void FinishLoop ( BRepBuilderGeometryId loopId )` |
| Method | GetResult | — | `` |
| Method | GetResult | — | `public Solid GetResult ()` |
| Method | GetResult(ExternalGeometryId, BRepBuilderPersistentIds) | — | `public ExternallyTaggedBRep GetResult ( ExternalGeometryId externalId , BRepBuilderPersistentIds brepPersistentIds )` |
| Method | IsPermittedSurfaceType | — | `public static bool IsPermittedSurfaceType ( Surface surface )` |
| Method | IsResultAvailable | — | `public bool IsResultAvailable ()` |
| Method | IsValidEdgeId | — | `public bool IsValidEdgeId ( BRepBuilderGeometryId edgeId )` |
| Method | IsValidFaceId | — | `public bool IsValidFaceId ( BRepBuilderGeometryId faceId )` |
| Method | IsValidLoopId | — | `public bool IsValidLoopId ( BRepBuilderGeometryId loopId )` |
| Method | IsValidPersistentIdsMap | — | `public bool IsValidPersistentIdsMap ( BRepBuilderPersistentIds brepPersistentIds )` |
| Method | RemovedSomeFaces | — | `public bool RemovedSomeFaces ()` |
| Method | SetAllowShortEdges | — | `public void SetAllowShortEdges ()` |
| Method | SetFaceMaterialId | — | `public void SetFaceMaterialId ( BRepBuilderGeometryId faceId , ElementId materialId )` |