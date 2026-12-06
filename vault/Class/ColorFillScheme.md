---
type: ColorFillScheme
namespace: Autodesk.Revit.DB
version: 2026
members: 24
tags: [revit-api, class]
---

# ColorFillScheme

`Autodesk.Revit.DB.ColorFillScheme` · Revit 2026 · 24 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AddEntry | — | `public void AddEntry ( ColorFillSchemeEntry entry )` |
| Method | AreEntriesConsistentWithScheme | — | `public EntryAndSchemeConsistency AreEntriesConsistentWithScheme ( IList < ColorFillSchemeEntry > entries )` |
| Method | CanDefineByRange | — | `public bool CanDefineByRange ()` |
| Method | CanRemoveEntry | — | `public bool CanRemoveEntry ( ColorFillSchemeEntry entry )` |
| Method | CanUpdateEntry | — | `public bool CanUpdateEntry ( ColorFillSchemeEntry entry )` |
| Method | Duplicate | — | `public ElementId Duplicate ( string name )` |
| Method | GetEntries | — | `public IList < ColorFillSchemeEntry > GetEntries ()` |
| Method | GetFormatOptions | — | `public FormatOptions GetFormatOptions ()` |
| Method | GetSupportedParameterIds | — | `public IList < ElementId > GetSupportedParameterIds ()` |
| Method | IsEntryConsistentWithScheme | — | `public EntryAndSchemeConsistency IsEntryConsistentWithScheme ( ColorFillSchemeEntry entry )` |
| Method | IsValidParameterDefinitionId | — | `public bool IsValidParameterDefinitionId ( ElementId parameterId )` |
| Method | IsValidSchemeName | — | `public bool IsValidSchemeName ( string name )` |
| Method | RemoveEntry | — | `public void RemoveEntry ( ColorFillSchemeEntry entry )` |
| Method | SetEntries | — | `public void SetEntries ( IList < ColorFillSchemeEntry > entries )` |
| Method | SetFormatOptions | — | `public void SetFormatOptions ( FormatOptions formatOptions )` |
| Method | SortEntries | — | `public void SortEntries ()` |
| Method | UpdateEntry | — | `public void UpdateEntry ( ColorFillSchemeEntry entry )` |
| Property | AreaSchemeId | — | `public ElementId AreaSchemeId { get ; }` |
| Property | CategoryId | — | `public ElementId CategoryId { get ; }` |
| Property | IsByRange | — | `public bool IsByRange { get ; set ; }` |
| Property | IsLinkedFilesIncluded | — | `public bool IsLinkedFilesIncluded { get ; set ; }` |
| Property | ParameterDefinition | — | `public ElementId ParameterDefinition { get ; set ; }` |
| Property | StorageType | — | `public StorageType StorageType { get ; }` |
| Property | Title | — | `public string Title { get ; set ; }` |