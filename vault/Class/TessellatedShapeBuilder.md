---
type: TessellatedShapeBuilder
namespace: Autodesk.Revit.DB
version: 2026
members: 19
tags: [revit-api, class]
---

# TessellatedShapeBuilder

`Autodesk.Revit.DB.TessellatedShapeBuilder` · Revit 2026 · 19 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | TessellatedShapeBuilder | — | `public TessellatedShapeBuilder ()` |
| Method | AddFace | — | `public void AddFace ( TessellatedFace face )` |
| Method | AreTargetAndFallbackCompatible | — | `public bool AreTargetAndFallbackCompatible ( TessellatedShapeBuilderTarget target , TessellatedShapeBuilderFallback fallback )` |
| Method | Build | — | `public void Build ()` |
| Method | CancelConnectedFaceSet | — | `public void CancelConnectedFaceSet ()` |
| Method | Clear | — | `public void Clear ()` |
| Method | CloseConnectedFaceSet | — | `public void CloseConnectedFaceSet ()` |
| Method | CreateMeshByExtrusion | — | `public static MeshFromGeometryOperationResult CreateMeshByExtrusion ( IList < CurveLoop > profileLoops , XYZ extrusionDirection , double extrusionDistance , ElementId materialId )` |
| Method | DoesFaceHaveEnoughLoopsAndVertices | — | `public bool DoesFaceHaveEnoughLoopsAndVertices ( TessellatedFace face )` |
| Method | GetBuildResult | — | `public TessellatedShapeBuilderResult GetBuildResult ()` |
| Method | OpenConnectedFaceSet | — | `public void OpenConnectedFaceSet ( bool isSolid )` |
| Property | Fallback | — | `public TessellatedShapeBuilderFallback Fallback { get ; set ; }` |
| Property | GraphicsStyleId | — | `public ElementId GraphicsStyleId { get ; set ; }` |
| Property | IsFaceSetOpen | — | `public bool IsFaceSetOpen { get ; }` |
| Property | LogInteger | — | `public int LogInteger { get ; set ; }` |
| Property | LogString | — | `public string LogString { get ; set ; }` |
| Property | NumberOfCompletedFaceSets | — | `public int NumberOfCompletedFaceSets { get ; }` |
| Property | OwnerInfo | — | `public string OwnerInfo { get ; set ; }` |
| Property | Target | — | `public TessellatedShapeBuilderTarget Target { get ; set ; }` |