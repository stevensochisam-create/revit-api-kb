---
type: StructuralSettings
namespace: Autodesk.Revit.DB.Structure
version: 2026
members: 19
tags: [revit-api, class]
---

# StructuralSettings

`Autodesk.Revit.DB.Structure.StructuralSettings` · Revit 2026 · 19 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | GetLoadForceVectorReprLine | — | `public XYZ GetLoadForceVectorReprLine ( LoadType loadType , XYZ forceVector )` |
| Method | GetStructuralSettings | — | `public static StructuralSettings GetStructuralSettings ( Document doc )` |
| Method | SetValuesForLoadsDisplayScaling | — | `public void SetValuesForLoadsDisplayScaling ( double minimumLoadValue , double minimumForceLineLength , double maximumLoadValue , double maximumForceLineLength )` |
| Property | BoundaryConditionAreaAndLineSymbolSpacing | — | `public double BoundaryConditionAreaAndLineSymbolSpacing { get ; set ; }` |
| Property | BoundaryConditionFamilySymbolFixed | — | `public ElementId BoundaryConditionFamilySymbolFixed { get ; set ; }` |
| Property | BoundaryConditionFamilySymbolPinned | — | `public ElementId BoundaryConditionFamilySymbolPinned { get ; set ; }` |
| Property | BoundaryConditionFamilySymbolRoller | — | `public ElementId BoundaryConditionFamilySymbolRoller { get ; set ; }` |
| Property | BoundaryConditionFamilySymbolUserDefined | — | `public ElementId BoundaryConditionFamilySymbolUserDefined { get ; set ; }` |
| Property | BoundarySetbackDisabledForSteelElements | — | `public bool BoundarySetbackDisabledForSteelElements { get ; set ; }` |
| Property | BraceAboveSymbol | — | `public ElementId BraceAboveSymbol { get ; set ; }` |
| Property | BraceBelowSymbol | — | `public ElementId BraceBelowSymbol { get ; set ; }` |
| Property | BraceParallelLineOffset | — | `public double BraceParallelLineOffset { get ; set ; }` |
| Property | KickerBraceSymbol | — | `public ElementId KickerBraceSymbol { get ; set ; }` |
| Property | ShowBraceAbove | — | `public bool ShowBraceAbove { get ; set ; }` |
| Property | ShowBraceBelow | — | `public bool ShowBraceBelow { get ; set ; }` |
| Property | SymbolicCutbackForBeamAndTruss | — | `public double SymbolicCutbackForBeamAndTruss { get ; set ; }` |
| Property | SymbolicCutbackForBrace | — | `public double SymbolicCutbackForBrace { get ; set ; }` |
| Property | SymbolicCutbackForColumn | — | `public double SymbolicCutbackForColumn { get ; set ; }` |
| Property | UseLoadsDisplayScaling | — | `public bool UseLoadsDisplayScaling { get ; set ; }` |