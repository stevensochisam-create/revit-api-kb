---
type: PipingSystemType
namespace: Autodesk.Revit.DB.Plumbing
version: 2026
members: 11
tags: [revit-api, class]
---

# PipingSystemType

`Autodesk.Revit.DB.Plumbing.PipingSystemType` · Revit 2026 · 11 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Create | — | `public static PipingSystemType Create ( Document ADoc , MEPSystemClassification systemClassification , string name )` |
| Method | ValidateRiseDropSymbolType | — | `public bool ValidateRiseDropSymbolType ( RiseDropSymbol risedropType )` |
| Property | FlowConversionMethod | — | `public FlowConversionMode FlowConversionMethod { get ; set ; }` |
| Property | FluidTemperature | — | `public double FluidTemperature { get ; set ; }` |
| Property | FluidType | — | `public ElementId FluidType { get ; set ; }` |
| Property | SingleLineBendDropType | — | `public RiseDropSymbol SingleLineBendDropType { get ; set ; }` |
| Property | SingleLineBendRiseType | — | `public RiseDropSymbol SingleLineBendRiseType { get ; set ; }` |
| Property | SingleLineJunctionDropType | — | `public RiseDropSymbol SingleLineJunctionDropType { get ; set ; }` |
| Property | SingleLineJunctionRiseType | — | `public RiseDropSymbol SingleLineJunctionRiseType { get ; set ; }` |
| Property | TwoLineDropType | — | `public RiseDropSymbol TwoLineDropType { get ; set ; }` |
| Property | TwoLineRiseType | — | `public RiseDropSymbol TwoLineRiseType { get ; set ; }` |