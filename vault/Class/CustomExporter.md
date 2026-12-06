---
type: CustomExporter
namespace: Autodesk.Revit.DB
version: 2026
members: 12
tags: [revit-api, class]
---

# CustomExporter

`Autodesk.Revit.DB.CustomExporter` · Revit 2026 · 12 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | CustomExporter | — | `public CustomExporter ( Document document , IExportContext context )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | Export | — | `` |
| Method | Export(IList<ElementId>) | — | `public void Export ( IList < ElementId > viewIds )` |
| Method | Export(View) | — | `public void Export ( View view )` |
| Method | IsRenderingSupported | — | `public static bool IsRenderingSupported ()` |
| Property | Export2DForceDisplayStyle | — | `public DisplayStyle Export2DForceDisplayStyle { get ; set ; }` |
| Property | Export2DGeometricObjectsIncludingPatternLines | — | `public bool Export2DGeometricObjectsIncludingPatternLines { get ; set ; }` |
| Property | Export2DIncludingAnnotationObjects | — | `public bool Export2DIncludingAnnotationObjects { get ; set ; }` |
| Property | IncludeGeometricObjects | — | `public bool IncludeGeometricObjects { get ; set ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | ShouldStopOnError | — | `public bool ShouldStopOnError { get ; set ; }` |