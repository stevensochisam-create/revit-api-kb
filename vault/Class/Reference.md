---
type: Reference
namespace: Autodesk.Revit.DB
version: 2026
members: 12
tags: [revit-api, class]
---

# Reference

`Autodesk.Revit.DB.Reference` · Revit 2026 · 12 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | Reference | — | `public Reference ( Element element )` |
| Method | Contains | — | `public bool Contains ( Reference reference )` |
| Method | ConvertToStableRepresentation | — | `public string ConvertToStableRepresentation ( Document document )` |
| Method | CreateLinkReference | — | `public Reference CreateLinkReference ( RevitLinkInstance revitLinkInstance )` |
| Method | CreateReferenceInLink | — | `public Reference CreateReferenceInLink ()` |
| Method | EqualTo | — | `public bool EqualTo ( Reference reference )` |
| Method | ParseFromStableRepresentation | — | `public static Reference ParseFromStableRepresentation ( Document document , string representation )` |
| Property | ElementId | — | `public ElementId ElementId { get ; }` |
| Property | ElementReferenceType | — | `public ElementReferenceType ElementReferenceType { get ; }` |
| Property | GlobalPoint | — | `public XYZ GlobalPoint { get ; }` |
| Property | LinkedElementId | — | `public ElementId LinkedElementId { get ; }` |
| Property | UVPoint | — | `public UV UVPoint { get ; }` |