---
type: RebarShapeDefinitionBySegments
namespace: Autodesk.Revit.DB.Structure
version: 2026
members: 19
tags: [revit-api, class]
---

# RebarShapeDefinitionBySegments

`Autodesk.Revit.DB.Structure.RebarShapeDefinitionBySegments` · Revit 2026 · 19 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | RebarShapeDefinitionBySegments | — | `public RebarShapeDefinitionBySegments ( Document doc , int numberOfSegments )` |
| Method | AddBendDefaultRadius | — | `public void AddBendDefaultRadius ( int vertexIndex , RebarShapeVertexTurn turn , RebarShapeBendAngle angle )` |
| Method | AddBendVariableRadius | — | `public void AddBendVariableRadius ( int vertexIndex , RebarShapeVertexTurn turn , RebarShapeBendAngle angle , ElementId paramId , bool measureIncludingBarThickness )` |
| Method | AddConstraintParallelToSegment | — | `public void AddConstraintParallelToSegment ( int iSegment , ElementId paramId , bool measureToOutsideOfBend0 , bool measureToOutsideOfBend1 )` |
| Method | AddConstraintToSegment | — | `public void AddConstraintToSegment ( int iSegment , ElementId paramId , double constraintDirCoordX , double constraintDirCoordY , int signOfZCoordOfCrossProductOfConstraintDirBySegmentDir , bool measureToOutsideOfBend0 ,` |
| Method | AddListeningDimensionBendToBend | — | `public void AddListeningDimensionBendToBend ( ElementId paramId , double constraintDirCoordX , double constraintDirCoordY , int iSegment0 , int iEnd0 , int iSegment1 , int iEnd1 )` |
| Method | AddListeningDimensionSegmentToBend | — | `public void AddListeningDimensionSegmentToBend ( ElementId paramId , double constraintDirCoordX , double constraintDirCoordY , int iSegment0 , int iSegment1 , int iEnd1 )` |
| Method | AddListeningDimensionSegmentToSegment | — | `public void AddListeningDimensionSegmentToSegment ( ElementId paramId , double constraintDirCoordX , double constraintDirCoordY , int iSegment0 , int iSegment1 )` |
| Method | GetSegment | — | `public RebarShapeSegment GetSegment ( int segmentIndex )` |
| Method | GetVertex | — | `public RebarShapeVertex GetVertex ( int vertexIndex )` |
| Method | RemoveParameterFromSegment | — | `public void RemoveParameterFromSegment ( int iSegment , ElementId paramId )` |
| Method | SetSegmentAs180DegreeBend | — | `` |
| Method | SetSegmentAs180DegreeBend(Int32) | — | `public void SetSegmentAs180DegreeBend ( int iSegment )` |
| Method | SetSegmentAs180DegreeBend(Int32, ElementId, Boolean) | — | `public void SetSegmentAs180DegreeBend ( int iSegment , ElementId paramId , bool measureToOutsideOfBend )` |
| Method | SetSegmentFixedDirection | — | `public void SetSegmentFixedDirection ( int iSegment , double vecCoordX , double vecCoordY )` |
| Method | SetSegmentVariableDirection | — | `public void SetSegmentVariableDirection ( int iSegment )` |
| Property | MajorSegmentIndex | — | `public int MajorSegmentIndex { get ; set ; }` |
| Property | NumberOfSegments | — | `public int NumberOfSegments { get ; }` |
| Property | NumberOfVertices | — | `public int NumberOfVertices { get ; }` |