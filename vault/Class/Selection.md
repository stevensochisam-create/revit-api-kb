---
type: Selection
namespace: Autodesk.Revit.UI.Selection
version: 2026
members: 30
tags: [revit-api, class]
---

# Selection

`Autodesk.Revit.UI.Selection.Selection` · Revit 2026 · 30 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetElementIds | — | `public ICollection < ElementId > GetElementIds ()` |
| Method | GetReferences | — | `public IList < Reference > GetReferences ()` |
| Method | PickBox | — | `` |
| Method | PickBox(PickBoxStyle) | — | `public PickedBox PickBox ( PickBoxStyle style )` |
| Method | PickBox(PickBoxStyle, String) | — | `public PickedBox PickBox ( PickBoxStyle style , string statusPrompt )` |
| Method | PickElementsByRectangle | — | `` |
| Method | PickElementsByRectangle | — | `public IList < Element > PickElementsByRectangle ()` |
| Method | PickElementsByRectangle(ISelectionFilter) | — | `public IList < Element > PickElementsByRectangle ( ISelectionFilter selectionFilter )` |
| Method | PickElementsByRectangle(ISelectionFilter, String) | — | `public IList < Element > PickElementsByRectangle ( ISelectionFilter selectionFilter , string statusPrompt )` |
| Method | PickElementsByRectangle(String) | — | `public IList < Element > PickElementsByRectangle ( string statusPrompt )` |
| Method | PickObject | — | `` |
| Method | PickObject(ObjectType) | — | `public Reference PickObject ( ObjectType objectType )` |
| Method | PickObject(ObjectType, ISelectionFilter) | — | `public Reference PickObject ( ObjectType objectType , ISelectionFilter selectionFilter )` |
| Method | PickObject(ObjectType, ISelectionFilter, String) | — | `public Reference PickObject ( ObjectType objectType , ISelectionFilter selectionFilter , string statusPrompt )` |
| Method | PickObject(ObjectType, String) | — | `public Reference PickObject ( ObjectType objectType , string statusPrompt )` |
| Method | PickObjects | — | `` |
| Method | PickObjects(ObjectType) | — | `public IList < Reference > PickObjects ( ObjectType objectType )` |
| Method | PickObjects(ObjectType, ISelectionFilter) | — | `public IList < Reference > PickObjects ( ObjectType objectType , ISelectionFilter selectionFilter )` |
| Method | PickObjects(ObjectType, ISelectionFilter, String) | — | `public IList < Reference > PickObjects ( ObjectType objectType , ISelectionFilter selectionFilter , string statusPrompt )` |
| Method | PickObjects(ObjectType, ISelectionFilter, String, IList<Reference>) | — | `public IList < Reference > PickObjects ( ObjectType objectType , ISelectionFilter selectionFilter , string statusPrompt , IList < Reference > pPreSelected )` |
| Method | PickObjects(ObjectType, String) | — | `public IList < Reference > PickObjects ( ObjectType objectType , string statusPrompt )` |
| Method | PickPoint | — | `` |
| Method | PickPoint | — | `public XYZ PickPoint ()` |
| Method | PickPoint(ObjectSnapTypes) | — | `public XYZ PickPoint ( ObjectSnapTypes snapSettings )` |
| Method | PickPoint(ObjectSnapTypes, String) | — | `public XYZ PickPoint ( ObjectSnapTypes snapSettings , string statusPrompt )` |
| Method | PickPoint(String) | — | `public XYZ PickPoint ( string statusPrompt )` |
| Method | SetElementIds | — | `public void SetElementIds ( ICollection < ElementId > elementIds )` |
| Method | SetReferences | — | `public void SetReferences ( IList < Reference > references )` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |