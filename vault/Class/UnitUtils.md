---
type: UnitUtils
namespace: Autodesk.Revit.DB
version: 2026
members: 14
tags: [revit-api, class]
---

# UnitUtils

`Autodesk.Revit.DB.UnitUtils` · Revit 2026 · 14 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Convert | — | `public static double Convert ( double value , ForgeTypeId currentUnitTypeId , ForgeTypeId desiredUnitTypeId )` |
| Method | ConvertFromInternalUnits | — | `public static double ConvertFromInternalUnits ( double value , ForgeTypeId unitTypeId )` |
| Method | ConvertToInternalUnits | — | `public static double ConvertToInternalUnits ( double value , ForgeTypeId unitTypeId )` |
| Method | GetAllDisciplines | — | `public static IList < ForgeTypeId > GetAllDisciplines ()` |
| Method | GetAllMeasurableSpecs | — | `public static IList < ForgeTypeId > GetAllMeasurableSpecs ()` |
| Method | GetAllUnits | — | `public static IList < ForgeTypeId > GetAllUnits ()` |
| Method | GetDiscipline | — | `public static ForgeTypeId GetDiscipline ( ForgeTypeId specTypeId )` |
| Method | GetTypeCatalogStringForSpec | — | `public static string GetTypeCatalogStringForSpec ( ForgeTypeId specTypeId )` |
| Method | GetTypeCatalogStringForUnit | — | `public static string GetTypeCatalogStringForUnit ( ForgeTypeId unitTypeId )` |
| Method | GetValidUnits | — | `public static IList < ForgeTypeId > GetValidUnits ( ForgeTypeId specTypeId )` |
| Method | IsMeasurableSpec | — | `public static bool IsMeasurableSpec ( ForgeTypeId specTypeId )` |
| Method | IsSymbol | — | `public static bool IsSymbol ( ForgeTypeId symbolTypeId )` |
| Method | IsUnit | — | `public static bool IsUnit ( ForgeTypeId unitTypeId )` |
| Method | IsValidUnit | — | `public static bool IsValidUnit ( ForgeTypeId specTypeId , ForgeTypeId unitTypeId )` |