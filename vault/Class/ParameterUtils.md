---
type: ParameterUtils
namespace: Autodesk.Revit.DB
version: 2026
members: 12
tags: [revit-api, class]
---

# ParameterUtils

`Autodesk.Revit.DB.ParameterUtils` · Revit 2026 · 12 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | DownloadCompanyName | — | `public static string DownloadCompanyName ( Document document , ForgeTypeId parameterTypeId )` |
| Method | DownloadParameter | — | `public static SharedParameterElement DownloadParameter ( Document document , ParameterDownloadOptions options , ForgeTypeId parameterTypeId )` |
| Method | DownloadParameterOptions | — | `public static ParameterDownloadOptions DownloadParameterOptions ( ForgeTypeId parameterTypeId )` |
| Method | GetAllBuiltInGroups | — | `public static IList < ForgeTypeId > GetAllBuiltInGroups ()` |
| Method | GetAllBuiltInParameters | — | `public static IList < ForgeTypeId > GetAllBuiltInParameters ()` |
| Method | GetBuiltInParameter | — | `public static BuiltInParameter GetBuiltInParameter ( ForgeTypeId parameterTypeId )` |
| Method | GetBuiltInParameterGroupTypeId | — | `public static ForgeTypeId GetBuiltInParameterGroupTypeId ( ForgeTypeId parameterTypeId )` |
| Method | GetParameterTypeId | — | `public static ForgeTypeId GetParameterTypeId ( BuiltInParameter builtInParam )` |
| Method | IsBuiltInGroup | — | `public static bool IsBuiltInGroup ( ForgeTypeId groupTypeId )` |
| Method | IsBuiltInParameter | — | `` |
| Method | IsBuiltInParameter(ElementId) | — | `public static bool IsBuiltInParameter ( ElementId parameterId )` |
| Method | IsBuiltInParameter(ForgeTypeId) | — | `public static bool IsBuiltInParameter ( ForgeTypeId parameterTypeId )` |