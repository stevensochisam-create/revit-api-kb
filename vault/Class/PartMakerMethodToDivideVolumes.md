---
type: PartMakerMethodToDivideVolumes
namespace: Autodesk.Revit.DB
version: 2026
members: 31
tags: [revit-api, class]
---

# PartMakerMethodToDivideVolumes

`Autodesk.Revit.DB.PartMakerMethodToDivideVolumes` · Revit 2026 · 31 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AddIntersectingReference | — | `public bool AddIntersectingReference ( ElementId intersectingReference , double offset )` |
| Method | AreElementsValidIntersectingReferences | — | `` |
| Method | AreElementsValidIntersectingReferences(Document, ICollection<ElementId>) | — | `public static bool AreElementsValidIntersectingReferences ( Document document , ICollection < ElementId > elementIds )` |
| Method | AreElementsValidIntersectingReferences(ICollection<ElementId>) | — | `public bool AreElementsValidIntersectingReferences ( ICollection < ElementId > elementIds )` |
| Method | CanBeDivisionProfile | — | `` |
| Method | CanBeDivisionProfile(ElementId) | — | `public bool CanBeDivisionProfile ( ElementId familyId )` |
| Method | CanBeDivisionProfile(ElementId, Document) | — | `public static bool CanBeDivisionProfile ( ElementId familyId , Document familyDocument )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetOffsetForIntersectingReference | — | `public double GetOffsetForIntersectingReference ( ElementId intersectingReference )` |
| Method | GetPlaneOfSketch | — | `public Plane GetPlaneOfSketch ()` |
| Method | GetSketchCurves | — | `public void GetSketchCurves ( out IList < Curve > curveArray )` |
| Method | GetSplitRefsOffsets | — | `public IDictionary < ElementId , double > GetSplitRefsOffsets ()` |
| Method | IsElementValidIntersectingReference | — | `` |
| Method | IsElementValidIntersectingReference(Document, ElementId) | — | `public static bool IsElementValidIntersectingReference ( Document document , ElementId elementId )` |
| Method | IsElementValidIntersectingReference(ElementId) | — | `public bool IsElementValidIntersectingReference ( ElementId elementId )` |
| Method | IsValidSketchPlane | — | `public static bool IsValidSketchPlane ( Document document , ElementId sketchPlaneId )` |
| Method | RemoveIntersectingReference | — | `public bool RemoveIntersectingReference ( ElementId intersectingReference )` |
| Method | SetOffsetForIntersectingReference | — | `public void SetOffsetForIntersectingReference ( ElementId intersectingReference , double offset )` |
| Method | UsesReference | — | `public bool UsesReference ( ElementId intersectingReference )` |
| Property | DivisionGap | — | `public double DivisionGap { get ; set ; }` |
| Property | DivisionPatternMirror | — | `public bool DivisionPatternMirror { get ; set ; }` |
| Property | DivisionRotationAngle | — | `public double DivisionRotationAngle { get ; set ; }` |
| Property | DivisionRuleId | — | `public ElementId DivisionRuleId { get ; set ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | ProfileFlipAcross | — | `public bool ProfileFlipAcross { get ; set ; }` |
| Property | ProfileFlipAlong | — | `public bool ProfileFlipAlong { get ; set ; }` |
| Property | ProfileMatch | — | `public PartEdgeConditionOrientation ProfileMatch { get ; set ; }` |
| Property | ProfileOffset | — | `public double ProfileOffset { get ; set ; }` |
| Property | ProfileType | — | `public ElementId ProfileType { get ; set ; }` |
| Property | UConstDivisionIndent | — | `public int UConstDivisionIndent { get ; set ; }` |
| Property | VConstDivisionIndent | — | `public int VConstDivisionIndent { get ; set ; }` |