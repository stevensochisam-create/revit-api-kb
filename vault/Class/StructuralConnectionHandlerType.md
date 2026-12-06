---
type: StructuralConnectionHandlerType
namespace: Autodesk.Revit.DB.Structure
version: 2026
members: 15
tags: [revit-api, class]
---

# StructuralConnectionHandlerType

`Autodesk.Revit.DB.Structure.StructuralConnectionHandlerType` · Revit 2026 · 15 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AddElementsToCustomConnection | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2026 and may be removed in a later version of Revit. Prefer updateCustomConnectionType instead.")] public static void AddElementsToCustomConnection ( StructuralCon` |
| Method | Create | — | `` |
| Method | Create(Document, String, Guid, String) | — | `public static StructuralConnectionHandlerType Create ( Document pADoc , string name , Guid guid , string familyName )` |
| Method | Create(Document, String, Guid, String, ElementId) | — | `public static StructuralConnectionHandlerType Create ( Document pADoc , string name , Guid guid , string familyName , ElementId categoryId )` |
| Method | Create(Document, String, Guid, String, ElementId, IList<ConnectionInputPointInfo>) | — | `public static StructuralConnectionHandlerType Create ( Document pADoc , string name , Guid guid , string familyName , ElementId categoryId , IList < ConnectionInputPointInfo > inputPointsInfo )` |
| Method | CreateDefaultStructuralConnectionHandlerType | — | `public static ElementId CreateDefaultStructuralConnectionHandlerType ( Document pADoc )` |
| Method | FindGenericConnectionType | — | `public static ElementId FindGenericConnectionType ( Document doc )` |
| Method | GetDefaultConnectionHandlerType | — | `public static ElementId GetDefaultConnectionHandlerType ( Document pADoc )` |
| Method | IsCustom | — | `public bool IsCustom ()` |
| Method | IsDetailed | — | `public bool IsDetailed ()` |
| Method | IsGeneric | — | `public bool IsGeneric ()` |
| Method | IsTypeNameValidForCustomConnection | — | `public static bool IsTypeNameValidForCustomConnection ( Document document , string typeName )` |
| Method | RemoveMainSubelementsFromCustomConnection | — | `[ ObsoleteAttribute ("This method is deprecated in Revit 2026 and may be removed in a later version of Revit. Prefer updateCustomConnectionType instead.")] public static void RemoveMainSubelementsFromCustomConnection ( S` |
| Method | UpdateCustomConnectionType | — | `public static void UpdateCustomConnectionType ( StructuralConnectionHandler structuralConnectionHandler , IList < Reference > addReferences , IList < Reference > removeReferences )` |
| Property | ConnectionGuid | — | `public Guid ConnectionGuid { get ; }` |