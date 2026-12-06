---
type: RebarConstraint
namespace: Autodesk.Revit.DB.Structure
version: 2026
members: 54
tags: [revit-api, class]
---

# RebarConstraint

`Autodesk.Revit.DB.Structure.RebarConstraint` · Revit 2026 · 54 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | ConstrainsRebarEnds | — | `public bool ConstrainsRebarEnds ()` |
| Method | Create | — | `public static RebarConstraint Create ( RebarConstrainedHandle handle , IList < Reference > targetReferences , bool isConstraintToCover , double offsetValue )` |
| Method | CreateConstraintToSurface | — | `public static RebarConstraint CreateConstraintToSurface ( RebarConstrainedHandle handle , Surface surface )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | FlipHandleOverTarget | — | `public void FlipHandleOverTarget ()` |
| Method | FlipSideForClearBarSpacingZeroDistanceConstraint | — | `public void FlipSideForClearBarSpacingZeroDistanceConstraint ()` |
| Method | GetConstraintType | — | `public RebarConstraintType GetConstraintType ()` |
| Method | GetCustomHandleTag | — | `public int GetCustomHandleTag ()` |
| Method | GetDistanceToTargetCover | — | `public double GetDistanceToTargetCover ()` |
| Method | GetDistanceToTargetHostFace | — | `public double GetDistanceToTargetHostFace ()` |
| Method | GetDistanceToTargetRebar | — | `public double GetDistanceToTargetRebar ()` |
| Method | GetPositiveOffsetDirectionForToOtherRebarConstraint | — | `public XYZ GetPositiveOffsetDirectionForToOtherRebarConstraint ()` |
| Method | GetRebarConstrainedHandle | — | `public RebarConstrainedHandle GetRebarConstrainedHandle ()` |
| Method | GetRebarConstraintTargetHostFaceType | — | `` |
| Method | GetRebarConstraintTargetHostFaceType | — | `public RebarConstraintTargetHostFaceType GetRebarConstraintTargetHostFaceType ()` |
| Method | GetRebarConstraintTargetHostFaceType(Int32) | — | `public RebarConstraintTargetHostFaceType GetRebarConstraintTargetHostFaceType ( int targetIndex )` |
| Method | GetSurfaceForConstraintToSurface | — | `public Surface GetSurfaceForConstraintToSurface ()` |
| Method | GetTargetCoverType | — | `public RebarCoverType GetTargetCoverType ( int targetIndex )` |
| Method | GetTargetElement | — | `` |
| Method | GetTargetElement | — | `public Element GetTargetElement ()` |
| Method | GetTargetElement(Int32) | — | `public Element GetTargetElement ( int targetIndex )` |
| Method | GetTargetHostFaceAndTransform | — | `public Face GetTargetHostFaceAndTransform ( int targetIndex , Transform faceTransform )` |
| Method | GetTargetHostFaceReference | — | `` |
| Method | GetTargetHostFaceReference | — | `public Reference GetTargetHostFaceReference ()` |
| Method | GetTargetHostFaceReference(Int32) | — | `public Reference GetTargetHostFaceReference ( int targetIndex )` |
| Method | GetTargetRebarAngleOnBarOrHookBend | — | `public int GetTargetRebarAngleOnBarOrHookBend ()` |
| Method | GetTargetRebarBendNumber | — | `public int GetTargetRebarBendNumber ()` |
| Method | GetTargetRebarConstraintType | — | `public TargetRebarConstraintType GetTargetRebarConstraintType ()` |
| Method | GetTargetRebarEdgeNumber | — | `public int GetTargetRebarEdgeNumber ()` |
| Method | GetTargetRebarHandleBehavior | — | `public RebarHandleBehavior GetTargetRebarHandleBehavior ()` |
| Method | GetTargetRebarHookBarEnd | — | `public int GetTargetRebarHookBarEnd ()` |
| Method | HasAnEdgeNumber | — | `public bool HasAnEdgeNumber ()` |
| Method | IsBindingHandleWithTarget | — | `public bool IsBindingHandleWithTarget ()` |
| Method | IsEqual | — | `public bool IsEqual ( RebarConstraint other )` |
| Method | IsFixedDistanceToHostFace | — | `public bool IsFixedDistanceToHostFace ()` |
| Method | IsReferenceValidForConstraint | — | `public bool IsReferenceValidForConstraint ( Reference targetReference )` |
| Method | IsToCover | — | `public bool IsToCover ()` |
| Method | IsToHostFaceOrCover | — | `public bool IsToHostFaceOrCover ()` |
| Method | IsToOtherRebar | — | `public bool IsToOtherRebar ()` |
| Method | IsToSurface | — | `public bool IsToSurface ()` |
| Method | IsUsingClearBarSpacing | — | `public bool IsUsingClearBarSpacing ()` |
| Method | IsValid | — | `public bool IsValid ()` |
| Method | IsValidSurfaceToConstraintHandleTo | — | `public static bool IsValidSurfaceToConstraintHandleTo ( RebarConstrainedHandle handle , Surface surface )` |
| Method | ReplaceReferenceTargets | — | `public void ReplaceReferenceTargets ( RebarConstrainedHandle handle , IList < Reference > targetReferences , bool isConstraintToCover , double offsetValue )` |
| Method | SetDistanceToTargetCover | — | `public void SetDistanceToTargetCover ( double distanceToTargetCover )` |
| Method | SetDistanceToTargetHostFace | — | `public void SetDistanceToTargetHostFace ( double offset )` |
| Method | SetDistanceToTargetRebar | — | `public void SetDistanceToTargetRebar ( double distanceToTargetRebar )` |
| Method | SetToBindHandleWithTarget | — | `public void SetToBindHandleWithTarget ( bool bindsHandleWithTarget )` |
| Method | SetToUseClearBarSpacing | — | `public void SetToUseClearBarSpacing ( bool useClearBarSpacing )` |
| Method | TargetIsBarBend | — | `public bool TargetIsBarBend ()` |
| Method | TargetIsHookBend | — | `public bool TargetIsHookBend ()` |
| Method | TargetRebarConstraintTypeIsEdge | — | `public bool TargetRebarConstraintTypeIsEdge ()` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | NumberOfTargets | — | `public int NumberOfTargets { get ; }` |