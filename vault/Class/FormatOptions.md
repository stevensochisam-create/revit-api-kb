---
type: FormatOptions
namespace: Autodesk.Revit.DB
version: 2026
members: 44
tags: [revit-api, class]
---

# FormatOptions

`Autodesk.Revit.DB.FormatOptions` · Revit 2026 · 44 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | FormatOptions | — | `` |
| Constructor | FormatOptions | — | `public FormatOptions ()` |
| Constructor | FormatOptions(ForgeTypeId) | — | `public FormatOptions ( ForgeTypeId unitTypeId )` |
| Constructor | FormatOptions(ForgeTypeId, ForgeTypeId) | — | `public FormatOptions ( ForgeTypeId unitTypeId , ForgeTypeId symbolTypeId )` |
| Constructor | FormatOptions(FormatOptions) | — | `public FormatOptions ( FormatOptions other )` |
| Method | CanHaveSymbol | — | `` |
| Method | CanHaveSymbol | — | `public bool CanHaveSymbol ()` |
| Method | CanHaveSymbol(ForgeTypeId) | — | `public static bool CanHaveSymbol ( ForgeTypeId unitTypeId )` |
| Method | CanSuppressLeadingZeros | — | `` |
| Method | CanSuppressLeadingZeros | — | `public bool CanSuppressLeadingZeros ()` |
| Method | CanSuppressLeadingZeros(ForgeTypeId) | — | `public static bool CanSuppressLeadingZeros ( ForgeTypeId unitTypeId )` |
| Method | CanSuppressSpaces | — | `` |
| Method | CanSuppressSpaces | — | `public bool CanSuppressSpaces ()` |
| Method | CanSuppressSpaces(ForgeTypeId) | — | `public static bool CanSuppressSpaces ( ForgeTypeId unitTypeId )` |
| Method | CanSuppressTrailingZeros | — | `` |
| Method | CanSuppressTrailingZeros | — | `public bool CanSuppressTrailingZeros ()` |
| Method | CanSuppressTrailingZeros(ForgeTypeId) | — | `public static bool CanSuppressTrailingZeros ( ForgeTypeId unitTypeId )` |
| Method | CanUsePlusPrefix | — | `` |
| Method | CanUsePlusPrefix | — | `public bool CanUsePlusPrefix ()` |
| Method | CanUsePlusPrefix(ForgeTypeId) | — | `public static bool CanUsePlusPrefix ( ForgeTypeId unitTypeId )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetSymbolTypeId | — | `public ForgeTypeId GetSymbolTypeId ()` |
| Method | GetUnitTypeId | — | `public ForgeTypeId GetUnitTypeId ()` |
| Method | GetValidSymbols | — | `` |
| Method | GetValidSymbols | — | `public IList < ForgeTypeId > GetValidSymbols ()` |
| Method | GetValidSymbols(ForgeTypeId) | — | `public static IList < ForgeTypeId > GetValidSymbols ( ForgeTypeId unitTypeId )` |
| Method | IsValidAccuracy | — | `` |
| Method | IsValidAccuracy(Double) | — | `public bool IsValidAccuracy ( double accuracy )` |
| Method | IsValidAccuracy(ForgeTypeId, Double) | — | `public static bool IsValidAccuracy ( ForgeTypeId unitTypeId , double accuracy )` |
| Method | IsValidForSpec | — | `public bool IsValidForSpec ( ForgeTypeId specTypeId )` |
| Method | IsValidSymbol | — | `` |
| Method | IsValidSymbol(ForgeTypeId) | — | `public bool IsValidSymbol ( ForgeTypeId symbolTypeId )` |
| Method | IsValidSymbol(ForgeTypeId, ForgeTypeId) | — | `public static bool IsValidSymbol ( ForgeTypeId unitTypeId , ForgeTypeId symbolTypeId )` |
| Method | SetSymbolTypeId | — | `public void SetSymbolTypeId ( ForgeTypeId symbolTypeId )` |
| Method | SetUnitTypeId | — | `public FormatOptions SetUnitTypeId ( ForgeTypeId unitTypeId )` |
| Property | Accuracy | — | `public double Accuracy { get ; set ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | RoundingMethod | — | `public RoundingMethod RoundingMethod { get ; set ; }` |
| Property | SuppressLeadingZeros | — | `public bool SuppressLeadingZeros { get ; set ; }` |
| Property | SuppressSpaces | — | `public bool SuppressSpaces { get ; set ; }` |
| Property | SuppressTrailingZeros | — | `public bool SuppressTrailingZeros { get ; set ; }` |
| Property | UseDefault | — | `public bool UseDefault { get ; set ; }` |
| Property | UseDigitGrouping | — | `public bool UseDigitGrouping { get ; set ; }` |
| Property | UsePlusPrefix | — | `public bool UsePlusPrefix { get ; set ; }` |