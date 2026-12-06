---
type: TemporaryViewModes
namespace: Autodesk.Revit.DB
version: 2026
members: 19
tags: [revit-api, class]
---

# TemporaryViewModes

`Autodesk.Revit.DB.TemporaryViewModes` · Revit 2026 · 19 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | DeactivateAllModes | — | `public void DeactivateAllModes ()` |
| Method | DeactivateMode | — | `public void DeactivateMode ( TemporaryViewMode mode )` |
| Method | GetCaption | — | `public string GetCaption ( TemporaryViewMode mode )` |
| Method | IsCustomized | — | `public bool IsCustomized ()` |
| Method | IsModeActive | — | `public bool IsModeActive ( TemporaryViewMode mode )` |
| Method | IsModeAvailable | — | `public bool IsModeAvailable ( TemporaryViewMode mode )` |
| Method | IsModeEnabled | — | `public bool IsModeEnabled ( TemporaryViewMode mode )` |
| Method | IsValidState | — | `public bool IsValidState ( PreviewFamilyVisibilityMode state )` |
| Method | RemoveCustomization | — | `public void RemoveCustomization ()` |
| Property | AcceleratedGraphicsMode | — | `public bool AcceleratedGraphicsMode { get ; set ; }` |
| Property | CustomColor | — | `public Color CustomColor { get ; set ; }` |
| Property | CustomTitle | — | `public string CustomTitle { get ; set ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | PreviewFamilyVisibility | — | `public PreviewFamilyVisibilityMode PreviewFamilyVisibility { get ; set ; }` |
| Property | PreviewFamilyVisibilityDefaultOnState | — | `public static bool PreviewFamilyVisibilityDefaultOnState { get ; set ; }` |
| Property | PreviewFamilyVisibilityDefaultUncutState | — | `public static bool PreviewFamilyVisibilityDefaultUncutState { get ; set ; }` |
| Property | RevealConstraints | — | `public bool RevealConstraints { get ; set ; }` |
| Property | RevealHiddenElements | — | `public bool RevealHiddenElements { get ; set ; }` |
| Property | WorksharingDisplay | — | `public WorksharingDisplayMode WorksharingDisplay { get ; set ; }` |