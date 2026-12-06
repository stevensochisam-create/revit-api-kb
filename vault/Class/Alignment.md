---
type: Alignment
namespace: Autodesk.Revit.DB.Infrastructure
version: 2026
members: 26
tags: [revit-api, class]
---

# Alignment

`Autodesk.Revit.DB.Infrastructure.Alignment` · Revit 2026 · 26 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Get | — | `` |
| Method | Get(Document, Guid) | — | `public static Alignment Get ( Document document , Guid guid )` |
| Method | Get(Element) | — | `public static Alignment Get ( Element alignmentElement )` |
| Method | GetAlignments | — | `` |
| Method | GetAlignments(Document) | — | `public static ICollection < Alignment > GetAlignments ( Document document )` |
| Method | GetAlignments(View) | — | `public static ICollection < Alignment > GetAlignments ( View view )` |
| Method | GetClosestPoint | — | `public XYZ GetClosestPoint ( XYZ point )` |
| Method | GetClosestStation | — | `public double GetClosestStation ( XYZ point )` |
| Method | GetDisplayedHorizontalCurveEndpoints | — | `public IList < HorizontalCurveEndpoint > GetDisplayedHorizontalCurveEndpoints ()` |
| Method | GetDistance | — | `public double GetDistance ( double fromStation , double toStation )` |
| Method | GetHCurveNormalAtStation | — | `public XYZ GetHCurveNormalAtStation ( double station )` |
| Method | GetHCurveTangentAtStation | — | `public XYZ GetHCurveTangentAtStation ( double station )` |
| Method | GetPointAtStation | — | `public XYZ GetPointAtStation ( double station )` |
| Method | GetVCurveNormalAtStation | — | `public XYZ GetVCurveNormalAtStation ( double station )` |
| Method | GetVCurveTangentAtStation | — | `public XYZ GetVCurveTangentAtStation ( double station )` |
| Method | IsValid | — | `` |
| Method | IsValid | — | `public bool IsValid ()` |
| Method | IsValid(Element) | — | `public static bool IsValid ( Element element )` |
| Property | Description | — | `public string Description { get ; }` |
| Property | DisplayedEndStation | — | `public double DisplayedEndStation { get ; }` |
| Property | DisplayedStartStation | — | `public double DisplayedStartStation { get ; }` |
| Property | Element | — | `public Element Element { get ; }` |
| Property | EndStation | — | `public double EndStation { get ; }` |
| Property | GUID | — | `public Guid GUID { get ; }` |
| Property | Name | — | `public string Name { get ; }` |
| Property | StartStation | — | `public double StartStation { get ; }` |