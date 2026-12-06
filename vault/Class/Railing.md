---
type: Railing
namespace: Autodesk.Revit.DB.Architecture
version: 2026
members: 23
tags: [revit-api, class]
---

# Railing

`Autodesk.Revit.DB.Architecture.Railing` · Revit 2026 · 23 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Create | — | `` |
| Method | Create(Document, CurveLoop, ElementId, ElementId) | — | `public static Railing Create ( Document document , CurveLoop curveLoop , ElementId railingTypeId , ElementId baseLevelId )` |
| Method | Create(Document, ElementId, ElementId, ElementId, RailingPlacementPosition) | — | `public static ISet < ElementId > Create ( Document document , ElementId multistoryStairsId , ElementId levelId , ElementId railingTypeId , RailingPlacementPosition placePosition )` |
| Method | Create(Document, ElementId, ElementId, RailingPlacementPosition) | — | `public static ICollection < ElementId > Create ( Document document , ElementId stairsOrRampId , ElementId railingTypeId , RailingPlacementPosition placePosition )` |
| Method | Flip | — | `public void Flip ()` |
| Method | GetHandRails | — | `public IList < ElementId > GetHandRails ()` |
| Method | GetMultistoryStairsPlacementLevels | — | `public ISet < ElementId > GetMultistoryStairsPlacementLevels ()` |
| Method | GetPath | — | `public IList < Curve > GetPath ()` |
| Method | GetSubelementOnLevel | — | `public Subelement GetSubelementOnLevel ( ElementId levelId )` |
| Method | IsValidHostForNewRailing | — | `public static bool IsValidHostForNewRailing ( Document document , ElementId elementId )` |
| Method | IsValidPathForRailing | — | `public static bool IsValidPathForRailing ( CurveLoop curveLoop )` |
| Method | RailingCanBeHostedByElement | — | `public bool RailingCanBeHostedByElement ( ElementId hostId )` |
| Method | RemoveHost | — | `public void RemoveHost ()` |
| Method | Reset | — | `public void Reset ()` |
| Method | ResetSupportPosition | — | `public void ResetSupportPosition ()` |
| Method | SetMultistoryStairsPlacementLevels | — | `public void SetMultistoryStairsPlacementLevels ( ISet < ElementId > levelIds )` |
| Method | SetPath | — | `public void SetPath ( CurveLoop curveLoop )` |
| Property | CanReset | — | `public bool CanReset { get ; }` |
| Property | Flipped | — | `public bool Flipped { get ; }` |
| Property | HasHost | — | `public bool HasHost { get ; }` |
| Property | HostId | — | `public ElementId HostId { get ; set ; }` |
| Property | IsDefault | — | `public bool IsDefault { get ; }` |
| Property | TopRail | — | `public ElementId TopRail { get ; }` |