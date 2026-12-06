---
type: ConceptualConstructionType
namespace: Autodesk.Revit.DB.Analysis
version: 2026
members: 14
tags: [revit-api, class]
---

# ConceptualConstructionType

`Autodesk.Revit.DB.Analysis.ConceptualConstructionType` · Revit 2026 · 14 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | GetAllConceptualConstructionsForCategory | — | `public static ICollection < ElementId > GetAllConceptualConstructionsForCategory ( Document ccda , ElementId massSubCategoryId )` |
| Method | GetFloorOrSlabConstructionType | — | `public static ElementId GetFloorOrSlabConstructionType ( Document ccda , ConceptualConstructionFloorSlabType typeEnum )` |
| Method | GetGBSId | — | `public int GetGBSId ( ElementId massSurfaceSubCategoryId )` |
| Method | GetOpeningConstructionType | — | `public static ElementId GetOpeningConstructionType ( Document ccda , ConceptualConstructionOpeningType typeEnum )` |
| Method | GetRoofConstructionType | — | `public static ElementId GetRoofConstructionType ( Document ccda , ConceptualConstructionRoofType typeEnum )` |
| Method | GetShadeConstructionType | — | `public static ElementId GetShadeConstructionType ( Document ccda , ConceptualConstructionShadeType typeEnum )` |
| Method | GetWallConstructionType | — | `public static ElementId GetWallConstructionType ( Document ccda , ConceptualConstructionWallType typeEnum )` |
| Method | GetWindowOrSkylightConstructionType | — | `public static ElementId GetWindowOrSkylightConstructionType ( Document ccda , ConceptualConstructionWindowSkylightType typeEnum )` |
| Method | IsValidConceptualConstructionId | — | `public static bool IsValidConceptualConstructionId ( Document ccda , ElementId constructionTypeId )` |
| Method | IsValidConceptualConstructionIdForCategory | — | `public static bool IsValidConceptualConstructionIdForCategory ( Document ccda , ElementId constructionTypeId , ElementId massSubcategoryId )` |
| Method | IsValidSubcategoryForMassSurfaceDatas | — | `public static bool IsValidSubcategoryForMassSurfaceDatas ( ElementId massSubCategoryId )` |
| Method | IsValidSurfaceSubcategoryForConstruction | — | `public bool IsValidSurfaceSubcategoryForConstruction ( ElementId massSurfaceSubcategoryId )` |
| Property | MassSurfaceSubCategoryId | — | `public ElementId MassSurfaceSubCategoryId { get ; }` |
| Property | MaterialId | — | `public ElementId MaterialId { get ; set ; }` |