---
type: RebarContainer
namespace: Autodesk.Revit.DB.Structure
version: 2026
members: 29
tags: [revit-api, class]
---

# RebarContainer

`Autodesk.Revit.DB.Structure.RebarContainer` · Revit 2026 · 29 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AppendItemFromCurves | — | `` |
| Method | AppendItemFromCurves(RebarStyle, RebarBarType, RebarHookType, RebarHookType, XYZ, IList<Curve>, RebarHookOrientation, RebarHookOrientation, Boolean, Boolean) | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2026 and may be removed in a later version of Revit. Please use RebarContainer.AppendItemFromCurves(RebarStyle style, RebarBarType barType, RebarHookType startHook` |
| Method | AppendItemFromCurves(RebarStyle, RebarBarType, RebarHookType, RebarHookType, XYZ, IList<Curve>, RebarTerminationOrientation, RebarTerminationOrientation, Boolean, Boolean) | — | `public RebarContainerItem AppendItemFromCurves ( RebarStyle style , RebarBarType barType , RebarHookType startHook , RebarHookType endHook , XYZ normal , IList < Curve > curves , RebarTerminationOrientation startHookOrie` |
| Method | AppendItemFromCurvesAndShape | — | `` |
| Method | AppendItemFromCurvesAndShape(RebarShape, RebarBarType, RebarHookType, RebarHookType, XYZ, IList<Curve>, RebarHookOrientation, RebarHookOrientation) | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2026 and may be removed in a later version of Revit. Please use RebarContainer.AppendItemFromCurvesAndShape(RebarShape rebarShape, RebarBarType barType, RebarHookT` |
| Method | AppendItemFromCurvesAndShape(RebarShape, RebarBarType, RebarHookType, RebarHookType, XYZ, IList<Curve>, RebarTerminationOrientation, RebarTerminationOrientation) | — | `public RebarContainerItem AppendItemFromCurvesAndShape ( RebarShape rebarShape , RebarBarType barType , RebarHookType startHook , RebarHookType endHook , XYZ normal , IList < Curve > curves , RebarTerminationOrientation ` |
| Method | AppendItemFromRebar | — | `public RebarContainerItem AppendItemFromRebar ( Rebar rebar )` |
| Method | AppendItemFromRebarShape | — | `public RebarContainerItem AppendItemFromRebarShape ( RebarShape rebarShape , RebarBarType barType , XYZ origin , XYZ xVector , XYZ yVector )` |
| Method | CanApplyPresentationMode | — | `public bool CanApplyPresentationMode ( View dBView )` |
| Method | ClearItems | — | `public void ClearItems ()` |
| Method | Contains | — | `public bool Contains ( RebarContainerItem item )` |
| Method | Create | — | `public static RebarContainer Create ( Document aDoc , Element hostElement , ElementId rebarContainerTypeId )` |
| Method | GetBasicIEnumerator | — | `internal virtual IEnumerator GetBasicIEnumerator ()` |
| Method | GetEnumerator | — | `public virtual IEnumerator < RebarContainerItem > GetEnumerator ()` |
| Method | GetHostId | — | `public ElementId GetHostId ()` |
| Method | GetItem | — | `public RebarContainerItem GetItem ( int itemIndex )` |
| Method | GetParametersManager | — | `public RebarContainerParameterManager GetParametersManager ()` |
| Method | GetRebarContainerIterator | — | `public RebarContainerIterator GetRebarContainerIterator ()` |
| Method | GetReinforcementRoundingManager | — | `public RebarRoundingManager GetReinforcementRoundingManager ()` |
| Method | HasPresentationOverrides | — | `public bool HasPresentationOverrides ( View dBView )` |
| Method | IsItemHidden | — | `public bool IsItemHidden ( View view , int itemIndex )` |
| Method | IsUnobscuredInView | — | `public bool IsUnobscuredInView ( View view )` |
| Method | RemoveItem | — | `public void RemoveItem ( RebarContainerItem pItem )` |
| Method | SetHostId | — | `public void SetHostId ( Document doc , ElementId hostId )` |
| Method | SetItemHiddenStatus | — | `public void SetItemHiddenStatus ( View view , int itemIndex , bool hide )` |
| Method | SetUnobscuredInView | — | `public void SetUnobscuredInView ( View view , bool unobscured )` |
| Property | ItemsCount | — | `public int ItemsCount { get ; }` |
| Property | PresentItemsAsSubelements | — | `public bool PresentItemsAsSubelements { get ; set ; }` |
| Property | ScheduleMark | — | `public string ScheduleMark { get ; set ; }` |