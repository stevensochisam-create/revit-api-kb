---
type: RevisionNumberingSequence
namespace: Autodesk.Revit.DB
version: 2026
members: 12
tags: [revit-api, class]
---

# RevisionNumberingSequence

`Autodesk.Revit.DB.RevisionNumberingSequence` · Revit 2026 · 12 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CreateAlphanumericSequence | — | `public static RevisionNumberingSequence CreateAlphanumericSequence ( Document document , string name , AlphanumericRevisionSettings settings )` |
| Method | CreateNumericSequence | — | `public static RevisionNumberingSequence CreateNumericSequence ( Document document , string name , NumericRevisionSettings settings )` |
| Method | GetAllRevisionNumberingSequences | — | `public static ISet < ElementId > GetAllRevisionNumberingSequences ( Document document )` |
| Method | GetAlphanumericRevisionSettings | — | `public AlphanumericRevisionSettings GetAlphanumericRevisionSettings ()` |
| Method | GetNumericRevisionSettings | — | `public NumericRevisionSettings GetNumericRevisionSettings ()` |
| Method | HasValidAlphanumericRevisionSettings | — | `public bool HasValidAlphanumericRevisionSettings ()` |
| Method | HasValidNumericRevisionSettings | — | `public bool HasValidNumericRevisionSettings ()` |
| Method | HasValidRevisionSettingsForNumberType | — | `public bool HasValidRevisionSettingsForNumberType ()` |
| Method | SetAlphanumericRevisionSettings | — | `public void SetAlphanumericRevisionSettings ( AlphanumericRevisionSettings settings )` |
| Method | SetNumericRevisionSettings | — | `public void SetNumericRevisionSettings ( NumericRevisionSettings settings )` |
| Property | NumberType | — | `public RevisionNumberType NumberType { get ; }` |
| Property | SequenceName | — | `public string SequenceName { get ; set ; }` |