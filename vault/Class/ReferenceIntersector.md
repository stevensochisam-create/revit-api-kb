---
type: ReferenceIntersector
namespace: Autodesk.Revit.DB
version: 2026
members: 16
tags: [revit-api, class]
---

# ReferenceIntersector

`Autodesk.Revit.DB.ReferenceIntersector` · Revit 2026 · 16 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | ReferenceIntersector | — | `` |
| Constructor | ReferenceIntersector(ElementFilter, FindReferenceTarget, View3D) | — | `public ReferenceIntersector ( ElementFilter filter , FindReferenceTarget targetType , View3D view3d )` |
| Constructor | ReferenceIntersector(ElementId, FindReferenceTarget, View3D) | — | `public ReferenceIntersector ( ElementId targetElementId , FindReferenceTarget targetType , View3D view3d )` |
| Constructor | ReferenceIntersector(ICollection<ElementId>, FindReferenceTarget, View3D) | — | `public ReferenceIntersector ( ICollection < ElementId > targetElementIds , FindReferenceTarget targetType , View3D view3d )` |
| Constructor | ReferenceIntersector(View3D) | — | `public ReferenceIntersector ( View3D view3d )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | Find | — | `public IList < ReferenceWithContext > Find ( XYZ origin , XYZ direction )` |
| Method | FindNearest | — | `public ReferenceWithContext FindNearest ( XYZ origin , XYZ direction )` |
| Method | GetFilter | — | `public ElementFilter GetFilter ()` |
| Method | GetTargetElementIds | — | `public ICollection < ElementId > GetTargetElementIds ()` |
| Method | SetFilter | — | `public void SetFilter ( ElementFilter filter )` |
| Method | SetTargetElementIds | — | `public void SetTargetElementIds ( ICollection < ElementId > elementIds )` |
| Property | FindReferencesInRevitLinks | — | `public bool FindReferencesInRevitLinks { get ; set ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | TargetType | — | `public FindReferenceTarget TargetType { get ; set ; }` |
| Property | ViewId | — | `public ElementId ViewId { get ; set ; }` |