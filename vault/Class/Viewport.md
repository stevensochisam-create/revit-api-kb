---
type: Viewport
namespace: Autodesk.Revit.DB
version: 2026
members: 19
tags: [revit-api, class]
---

# Viewport

`Autodesk.Revit.DB.Viewport` · Revit 2026 · 19 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CanAddViewToSheet | — | `public static bool CanAddViewToSheet ( Document document , ElementId viewSheetId , ElementId viewId )` |
| Method | Create | — | `public static Viewport Create ( Document document , ElementId viewSheetId , ElementId viewId , XYZ point )` |
| Method | GetBoxCenter | — | `public XYZ GetBoxCenter ()` |
| Method | GetBoxOutline | — | `public Outline GetBoxOutline ()` |
| Method | GetLabelOutline | — | `public Outline GetLabelOutline ()` |
| Method | GetPositionAtViewAnchor | — | `public XYZ GetPositionAtViewAnchor ( ViewAnchor viewAnchor )` |
| Method | GetProjectionToSheetTransform | — | `public Transform GetProjectionToSheetTransform ()` |
| Method | HasViewportTransforms | — | `public bool HasViewportTransforms ()` |
| Method | IsViewIdValidForViewport | — | `public bool IsViewIdValidForViewport ( ElementId viewId )` |
| Method | SetBoxCenter | — | `public void SetBoxCenter ( XYZ newCenterPoint )` |
| Method | SetViewAnchorAndPosition | — | `public void SetViewAnchorAndPosition ( ViewAnchor viewAnchor , XYZ position )` |
| Property | LabelLineLength | — | `public double LabelLineLength { get ; set ; }` |
| Property | LabelOffset | — | `public XYZ LabelOffset { get ; set ; }` |
| Property | Rotation | — | `public ViewportRotation Rotation { get ; set ; }` |
| Property | SheetId | — | `public ElementId SheetId { get ; }` |
| Property | ViewAnchor | — | `public ViewAnchor ViewAnchor { get ; }` |
| Property | ViewId | — | `public ElementId ViewId { get ; set ; }` |
| Property | ViewPosition | — | `public XYZ ViewPosition { get ; }` |
| Property | ViewportPositioning | — | `[ ObsoleteAttribute ("This property is deprecated in Revit 2026 and may be removed in a future version of Revit. Please use ViewAnchor instead.")] public ViewportPositioning ViewportPositioning { get ; set ; }` |