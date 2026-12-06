---
type: SketchEditScope
namespace: Autodesk.Revit.DB
version: 2026
members: 6
tags: [revit-api, class]
---

# SketchEditScope

`Autodesk.Revit.DB.SketchEditScope` · Revit 2026 · 6 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | SketchEditScope | — | `public SketchEditScope ( Document document , string transactionName )` |
| Method | IsElementWithoutSketch | — | `public bool IsElementWithoutSketch ( ElementId elementId )` |
| Method | IsSketchEditingSupported | — | `public bool IsSketchEditingSupported ( ElementId sketchId )` |
| Method | IsSketchEditingSupportedForSketchBasedElement | — | `public bool IsSketchEditingSupportedForSketchBasedElement ( ElementId elemId )` |
| Method | Start | — | `public void Start ( ElementId sketchId )` |
| Method | StartWithNewSketch | — | `public void StartWithNewSketch ( ElementId elementId )` |