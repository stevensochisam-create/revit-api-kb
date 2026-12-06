---
type: UnitFormatUtils
namespace: Autodesk.Revit.DB
version: 2026
members: 8
tags: [revit-api, class]
---

# UnitFormatUtils

`Autodesk.Revit.DB.UnitFormatUtils` · Revit 2026 · 8 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Format | — | `` |
| Method | Format(Units, ForgeTypeId, Double, Boolean) | — | `public static string Format ( Units units , ForgeTypeId specTypeId , double value , bool forEditing )` |
| Method | Format(Units, ForgeTypeId, Double, Boolean, FormatValueOptions) | — | `public static string Format ( Units units , ForgeTypeId specTypeId , double value , bool forEditing , FormatValueOptions formatValueOptions )` |
| Method | TryParse | — | `` |
| Method | TryParse(Units, ForgeTypeId, String, Double) | — | `public static bool TryParse ( Units units , ForgeTypeId specTypeId , string stringToParse , out double value )` |
| Method | TryParse(Units, ForgeTypeId, String, Double, String) | — | `public static bool TryParse ( Units units , ForgeTypeId specTypeId , string stringToParse , out double value , out string message )` |
| Method | TryParse(Units, ForgeTypeId, String, ValueParsingOptions, Double) | — | `public static bool TryParse ( Units units , ForgeTypeId specTypeId , string stringToParse , ValueParsingOptions valueParsingOptions , out double value )` |
| Method | TryParse(Units, ForgeTypeId, String, ValueParsingOptions, Double, String) | — | `public static bool TryParse ( Units units , ForgeTypeId specTypeId , string stringToParse , ValueParsingOptions valueParsingOptions , out double value , out string message )` |