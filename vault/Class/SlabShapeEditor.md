---
type: SlabShapeEditor
namespace: Autodesk.Revit.DB
version: 2026
members: 16
tags: [revit-api, class]
---

# SlabShapeEditor

`Autodesk.Revit.DB.SlabShapeEditor` · Revit 2026 · 16 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AddPoint | — | `public SlabShapeVertex AddPoint ( XYZ point )` |
| Method | AddPoints | — | `public IList < SlabShapeVertex > AddPoints ( IList < XYZ > points )` |
| Method | AddSplitLine | — | `public IList < SlabShapeCrease > AddSplitLine ( SlabShapeVertex startVertex , SlabShapeVertex endVertex )` |
| Method | CreateCreasesFromFoldingLines | — | `public void CreateCreasesFromFoldingLines ( Element hostObj , IList < Reference > references )` |
| Method | DeletePoint | — | `public bool DeletePoint ( SlabShapeVertex vertex )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | Enable | — | `public void Enable ()` |
| Method | ModifySubElement | — | `` |
| Method | ModifySubElement(SlabShapeCrease, Double) | — | `public void ModifySubElement ( SlabShapeCrease crease , double offset )` |
| Method | ModifySubElement(SlabShapeVertex, Double) | — | `public void ModifySubElement ( SlabShapeVertex vertex , double offset )` |
| Method | PickSupport | — | `public void PickSupport ( Line gLine )` |
| Method | ResetSlabShape | — | `public void ResetSlabShape ()` |
| Property | IsEnabled | — | `public bool IsEnabled { get ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | SlabShapeCreases | — | `public SlabShapeCreaseArray SlabShapeCreases { get ; }` |
| Property | SlabShapeVertices | — | `public SlabShapeVertexArray SlabShapeVertices { get ; }` |