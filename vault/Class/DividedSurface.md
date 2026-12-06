---
type: DividedSurface
namespace: Autodesk.Revit.DB
version: 2026
members: 29
tags: [revit-api, class]
---

# DividedSurface

`Autodesk.Revit.DB.DividedSurface` · Revit 2026 · 29 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AddIntersectionElement | — | `public void AddIntersectionElement ( ElementId newIntersectionElemId )` |
| Method | CanBeDivided | — | `public static bool CanBeDivided ( Document document , Reference reference )` |
| Method | CanBeIntersectionElement | — | `public bool CanBeIntersectionElement ( ElementId id )` |
| Method | Create | — | `public static DividedSurface Create ( Document document , Reference faceReference )` |
| Method | GetAllIntersectionElements | — | `public ICollection < ElementId > GetAllIntersectionElements ()` |
| Method | GetDividedSurfaceForReference | — | `public static DividedSurface GetDividedSurfaceForReference ( Document document , Reference faceReference )` |
| Method | GetGridNodeLocation | — | `public GridNodeLocation GetGridNodeLocation ( GridNode gridNode )` |
| Method | GetGridNodeReference | — | `public Reference GetGridNodeReference ( GridNode gridNode )` |
| Method | GetGridNodeUV | — | `public UV GetGridNodeUV ( GridNode gridNode )` |
| Method | GetGridSegmentReference | — | `public Reference GetGridSegmentReference ( GridNode gridNode , GridSegmentDirection gridSegmentDirection )` |
| Method | GetReferencesWithDividedSurfaces | — | `public static IList < Reference > GetReferencesWithDividedSurfaces ( Element host )` |
| Method | GetTileFamilyInstance | — | `public FamilyInstance GetTileFamilyInstance ( GridNode gridNode , int tileIndex )` |
| Method | GetTileReference | — | `public Reference GetTileReference ( GridNode gridNode , int tileIndex )` |
| Method | IsSeedNode | — | `public bool IsSeedNode ( GridNode gridNode )` |
| Method | RemoveAllIntersectionElements | — | `public void RemoveAllIntersectionElements ()` |
| Method | RemoveIntersectionElement | — | `public void RemoveIntersectionElement ( ElementId referenceElemIdToRemove )` |
| Property | AllGridRotation | — | `public double AllGridRotation { get ; set ; }` |
| Property | BorderTile | — | `public BorderTile BorderTile { get ; set ; }` |
| Property | ComponentRotation | — | `public ComponentRotation ComponentRotation { get ; set ; }` |
| Property | Host | — | `public Element Host { get ; }` |
| Property | HostReference | — | `public Reference HostReference { get ; }` |
| Property | IsComponentFlipped | — | `public bool IsComponentFlipped { get ; set ; }` |
| Property | IsComponentMirrored | — | `public bool IsComponentMirrored { get ; set ; }` |
| Property | NumberOfUGridlines | — | `public int NumberOfUGridlines { get ; }` |
| Property | NumberOfVGridlines | — | `public int NumberOfVGridlines { get ; }` |
| Property | UPatternIndent | — | `public int UPatternIndent { get ; set ; }` |
| Property | USpacingRule | — | `public SpacingRule USpacingRule { get ; }` |
| Property | VPatternIndent | — | `public int VPatternIndent { get ; set ; }` |
| Property | VSpacingRule | — | `public SpacingRule VSpacingRule { get ; }` |