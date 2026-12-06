---
type: Category
namespace: Autodesk.Revit.DB
version: 2026
members: 30
tags: [revit-api, class]
---

# Category

`Autodesk.Revit.DB.Category` · Revit 2026 · 30 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | GetBuiltInCategory | — | `public static BuiltInCategory GetBuiltInCategory ( ForgeTypeId categoryTypeId )` |
| Method | GetBuiltInCategoryTypeId | — | `public static ForgeTypeId GetBuiltInCategoryTypeId ( BuiltInCategory categoryId )` |
| Method | GetCategory | — | `` |
| Method | GetCategory(Document, BuiltInCategory) | — | `public static Category GetCategory ( Document document , BuiltInCategory categoryId )` |
| Method | GetCategory(Document, ElementId) | — | `public static Category GetCategory ( Document document , ElementId categoryId )` |
| Method | GetGraphicsStyle | — | `public GraphicsStyle GetGraphicsStyle ( GraphicsStyleType graphicsStyleType )` |
| Method | GetHashCode | — | `public override int GetHashCode ()` |
| Method | GetLinePatternId | — | `public ElementId GetLinePatternId ( GraphicsStyleType graphicsStyleType )` |
| Method | GetLineWeight | — | `public int ? GetLineWeight ( GraphicsStyleType graphicsStyleType )` |
| Method | IsBuiltInCategory | — | `public static bool IsBuiltInCategory ( ForgeTypeId categoryTypeId )` |
| Method | IsBuiltInCategoryValid | — | `public static bool IsBuiltInCategoryValid ( BuiltInCategory builtInCategory )` |
| Method | SetLinePatternId | — | `public void SetLinePatternId ( ElementId linePatternId , GraphicsStyleType graphicsStyleType )` |
| Method | SetLineWeight | — | `public void SetLineWeight ( int lineWeight , GraphicsStyleType graphicsStyleType )` |
| Property | AllowsBoundParameters | — | `public bool AllowsBoundParameters { get ; }` |
| Property | AllowsVisibilityControl | — | `public bool this [ View view ] { get ; }` |
| Property | BuiltInCategory | — | `public BuiltInCategory BuiltInCategory { get ; }` |
| Property | CanAddSubcategory | — | `public bool CanAddSubcategory { get ; }` |
| Property | CategoryType | — | `public CategoryType CategoryType { get ; }` |
| Property | HasMaterialQuantities | — | `public bool HasMaterialQuantities { get ; }` |
| Property | Id | — | `public ElementId Id { get ; }` |
| Property | IsCuttable | — | `public bool IsCuttable { get ; }` |
| Property | IsTagCategory | — | `public bool IsTagCategory { get ; }` |
| Property | IsValid | — | `public bool IsValid { get ; }` |
| Property | IsVisibleInUI | — | `public bool IsVisibleInUI { get ; }` |
| Property | LineColor | — | `public Color LineColor { get ; set ; }` |
| Property | Material | — | `public Material Material { get ; set ; }` |
| Property | Name | — | `public string Name { get ; }` |
| Property | Parent | — | `public Category Parent { get ; }` |
| Property | SubCategories | — | `public CategoryNameMap SubCategories { get ; }` |
| Property | Visible | — | `public bool this [ View view ] { get ; set ; }` |