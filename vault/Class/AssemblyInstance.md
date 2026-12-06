---
type: AssemblyInstance
namespace: Autodesk.Revit.DB
version: 2026
members: 19
tags: [revit-api, class]
---

# AssemblyInstance

`Autodesk.Revit.DB.AssemblyInstance` · Revit 2026 · 19 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AddMemberIds | — | `public void AddMemberIds ( ICollection < ElementId > memberIds )` |
| Method | AllowsAssemblyViewCreation | — | `public bool AllowsAssemblyViewCreation ()` |
| Method | AreElementsValidForAssembly | — | `public static bool AreElementsValidForAssembly ( Document document , ICollection < ElementId > assemblyMemberIds , ElementId assemblyId )` |
| Method | CanRemoveElementsFromAssembly | — | `public static bool CanRemoveElementsFromAssembly ( AssemblyInstance assemblyInstance , ICollection < ElementId > memberIds )` |
| Method | CompareAssemblyInstances | — | `public static AssemblyDifference CompareAssemblyInstances ( AssemblyInstance instance1 , AssemblyInstance instance2 )` |
| Method | Create | — | `public static AssemblyInstance Create ( Document document , ICollection < ElementId > assemblyMemberIds , ElementId namingCategoryId )` |
| Method | Disassemble | — | `public ICollection < ElementId > Disassemble ()` |
| Method | GetCenter | — | `public XYZ GetCenter ()` |
| Method | GetMemberIds | — | `public ICollection < ElementId > GetMemberIds ()` |
| Method | GetTransform | — | `public Transform GetTransform ()` |
| Method | IsMember | — | `public bool IsMember ( ElementId id )` |
| Method | IsValidNamingCategory | — | `public static bool IsValidNamingCategory ( Document document , ElementId namingCategoryId , ICollection < ElementId > assemblyMemberIds )` |
| Method | PlaceInstance | — | `public static AssemblyInstance PlaceInstance ( Document document , ElementId assemblyTypeId , XYZ location )` |
| Method | RemoveMemberIds | — | `public void RemoveMemberIds ( ICollection < ElementId > memberIds )` |
| Method | SetMemberIds | — | `public void SetMemberIds ( ICollection < ElementId > memberIds )` |
| Method | SetTransform | — | `public void SetTransform ( Transform trf )` |
| Property | AssemblyTypeName | — | `public string AssemblyTypeName { get ; set ; }` |
| Property | Location | — | `public override Location Location { get ; }` |
| Property | NamingCategoryId | — | `public ElementId NamingCategoryId { get ; set ; }` |