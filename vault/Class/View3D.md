---
type: View3D
namespace: Autodesk.Revit.DB
version: 2026
members: 30
tags: [revit-api, class]
---

# View3D

`Autodesk.Revit.DB.View3D` · Revit 2026 · 30 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CanResetCameraTarget | — | `public bool CanResetCameraTarget ()` |
| Method | CanSaveOrientation | — | `public bool CanSaveOrientation ()` |
| Method | CanToggleBetweenPerspectiveAndIsometric | — | `public bool CanToggleBetweenPerspectiveAndIsometric ()` |
| Method | CreateIsometric | — | `public static View3D CreateIsometric ( Document document , ElementId viewFamilyTypeId )` |
| Method | CreatePerspective | — | `public static View3D CreatePerspective ( Document document , ElementId viewFamilyTypeId )` |
| Method | GetLevelsThatShowGrids | — | `public ISet < ElementId > GetLevelsThatShowGrids ()` |
| Method | GetOrientation | — | `public ViewOrientation3D GetOrientation ()` |
| Method | GetRenderingSettings | — | `public RenderingSettings GetRenderingSettings ()` |
| Method | GetSavedOrientation | — | `public ViewOrientation3D GetSavedOrientation ()` |
| Method | GetSectionBox | — | `public BoundingBoxXYZ GetSectionBox ()` |
| Method | HasBeenLocked | — | `public bool HasBeenLocked ()` |
| Method | HideGridsOnLevel | — | `public void HideGridsOnLevel ( ElementId levelId )` |
| Method | OrientTo | — | `public void OrientTo ( XYZ forwardDirection )` |
| Method | ResetCameraTarget | — | `public void ResetCameraTarget ()` |
| Method | RestoreOrientationAndLock | — | `public void RestoreOrientationAndLock ()` |
| Method | SaveOrientation | — | `public void SaveOrientation ()` |
| Method | SaveOrientationAndLock | — | `public void SaveOrientationAndLock ()` |
| Method | ScalePerspectiveCropBox | — | `public void ScalePerspectiveCropBox ( double multiplier )` |
| Method | SetOrientation | — | `public void SetOrientation ( ViewOrientation3D newViewOrientation3D )` |
| Method | SetRenderingSettings | — | `public void SetRenderingSettings ( RenderingSettings settings )` |
| Method | SetSectionBox | — | `public void SetSectionBox ( BoundingBoxXYZ boundingBoxXYZ )` |
| Method | ShowGridsOnLevel | — | `public void ShowGridsOnLevel ( ElementId levelId )` |
| Method | ShowGridsOnLevels | — | `public void ShowGridsOnLevels ( ISet < ElementId > levelsIds )` |
| Method | ToggleToIsometric | — | `public void ToggleToIsometric ()` |
| Method | ToggleToPerspective | — | `public void ToggleToPerspective ()` |
| Method | Unlock | — | `public void Unlock ()` |
| Property | IsLocked | — | `public bool IsLocked { get ; }` |
| Property | IsPerspective | — | `public bool IsPerspective { get ; }` |
| Property | IsSectionBoxActive | — | `public bool IsSectionBoxActive { get ; set ; }` |
| Property | ProjectGridsOnSectionBox | — | `public bool ProjectGridsOnSectionBox { get ; set ; }` |