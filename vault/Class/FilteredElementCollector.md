---
type: FilteredElementCollector
namespace: Autodesk.Revit.DB
version: 2026
members: 30
tags: [revit-api, class]
---

# FilteredElementCollector

`Autodesk.Revit.DB.FilteredElementCollector` · Revit 2026 · 30 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | FilteredElementCollector | — | `` |
| Constructor | FilteredElementCollector(Document) | — | `public FilteredElementCollector ( Document document )` |
| Constructor | FilteredElementCollector(Document, ElementId) | — | `public FilteredElementCollector ( Document document , ElementId viewId )` |
| Constructor | FilteredElementCollector(Document, ElementId, ElementId) | — | `public FilteredElementCollector ( Document hostDocument , ElementId viewId , ElementId linkId )` |
| Constructor | FilteredElementCollector(Document, ICollection<ElementId>) | — | `public FilteredElementCollector ( Document document , ICollection < ElementId > elementIds )` |
| Method | ContainedInDesignOption | — | `public FilteredElementCollector ContainedInDesignOption ( ElementId designOptionId )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | Excluding | — | `public FilteredElementCollector Excluding ( ICollection < ElementId > idsToExclude )` |
| Method | FirstElement | — | `public Element FirstElement ()` |
| Method | FirstElementId | — | `public ElementId FirstElementId ()` |
| Method | GetBasicIEnumerator | — | `internal virtual IEnumerator GetBasicIEnumerator ()` |
| Method | GetElementCount | — | `public int GetElementCount ()` |
| Method | GetElementIdIterator | — | `public FilteredElementIdIterator GetElementIdIterator ()` |
| Method | GetElementIterator | — | `public FilteredElementIterator GetElementIterator ()` |
| Method | GetEnumerator | — | `public virtual IEnumerator < Element > GetEnumerator ()` |
| Method | IntersectWith | — | `public FilteredElementCollector IntersectWith ( FilteredElementCollector other )` |
| Method | IsViewValidForElementIteration | — | `public static bool IsViewValidForElementIteration ( Document document , ElementId viewId )` |
| Method | OfCategory | — | `public FilteredElementCollector OfCategory ( BuiltInCategory category )` |
| Method | OfCategoryId | — | `public FilteredElementCollector OfCategoryId ( ElementId categoryId )` |
| Method | OfClass | — | `public FilteredElementCollector OfClass ( Type type )` |
| Method | OwnedByView | — | `public FilteredElementCollector OwnedByView ( ElementId viewId )` |
| Method | ToElementIds | — | `public ICollection < ElementId > ToElementIds ()` |
| Method | ToElements | — | `public IList < Element > ToElements ()` |
| Method | UnionWith | — | `public FilteredElementCollector UnionWith ( FilteredElementCollector other )` |
| Method | WhereElementIsCurveDriven | — | `public FilteredElementCollector WhereElementIsCurveDriven ()` |
| Method | WhereElementIsElementType | — | `public FilteredElementCollector WhereElementIsElementType ()` |
| Method | WhereElementIsNotElementType | — | `public FilteredElementCollector WhereElementIsNotElementType ()` |
| Method | WhereElementIsViewIndependent | — | `public FilteredElementCollector WhereElementIsViewIndependent ()` |
| Method | WherePasses | — | `public FilteredElementCollector WherePasses ( ElementFilter filter )` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |