---
type: Family
namespace: Autodesk.Revit.DB
version: 2026
members: 25
tags: [revit-api, class]
---

# Family

`Autodesk.Revit.DB.Family` · Revit 2026 · 25 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CanHaveStructuralSection | — | `public bool CanHaveStructuralSection ()` |
| Method | CanLoadFamilies | — | `public static bool CanLoadFamilies ( Document document )` |
| Method | ExtractPartAtom | — | `public void ExtractPartAtom ( string xmlFilePath )` |
| Method | GetFamilySymbolIds | — | `public ISet < ElementId > GetFamilySymbolIds ()` |
| Method | GetFamilyTypeParameterValues | — | `public ISet < ElementId > GetFamilyTypeParameterValues ( ElementId parameterId )` |
| Method | HasLargeSketches | — | `public bool HasLargeSketches ()` |
| Method | IsAppropriateCategoryId | — | `public bool IsAppropriateCategoryId ( ElementId categoryId )` |
| Property | CurtainPanelHorizontalSpacing | — | `public double CurtainPanelHorizontalSpacing { get ; set ; }` |
| Property | CurtainPanelTilePattern | — | `public TilePatternsBuiltIn CurtainPanelTilePattern { get ; }` |
| Property | CurtainPanelVerticalSpacing | — | `public double CurtainPanelVerticalSpacing { get ; set ; }` |
| Property | FamilyCategory | — | `public Category FamilyCategory { get ; set ; }` |
| Property | FamilyCategoryId | — | `public ElementId FamilyCategoryId { get ; set ; }` |
| Property | FamilyPlacementType | — | `public FamilyPlacementType FamilyPlacementType { get ; }` |
| Property | IsConceptualMassFamily | — | `public bool IsConceptualMassFamily { get ; }` |
| Property | IsCurtainPanelFamily | — | `public bool IsCurtainPanelFamily { get ; }` |
| Property | IsEditable | — | `public bool IsEditable { get ; }` |
| Property | IsInPlace | — | `public bool IsInPlace { get ; }` |
| Property | IsOwnerFamily | — | `public bool IsOwnerFamily { get ; }` |
| Property | IsParametric | — | `public bool IsParametric { get ; }` |
| Property | IsUserCreated | — | `public bool IsUserCreated { get ; }` |
| Property | ShowSpatialElementCalculationPoint | — | `public bool ShowSpatialElementCalculationPoint { get ; set ; }` |
| Property | StructuralCodeName | — | `public string StructuralCodeName { get ; set ; }` |
| Property | StructuralFamilyNameKey | — | `public string StructuralFamilyNameKey { get ; set ; }` |
| Property | StructuralMaterialType | — | `public StructuralMaterialType StructuralMaterialType { get ; }` |
| Property | StructuralSectionShape | — | `public StructuralSectionShape StructuralSectionShape { get ; set ; }` |