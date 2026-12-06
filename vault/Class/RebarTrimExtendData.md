---
type: RebarTrimExtendData
namespace: Autodesk.Revit.DB.Structure
version: 2026
members: 12
tags: [revit-api, class]
---

# RebarTrimExtendData

`Autodesk.Revit.DB.Structure.RebarTrimExtendData` · Revit 2026 · 12 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AddBarGeometry | — | `` |
| Method | AddBarGeometry(CurveLoop) | — | `public RebarFreeFormValidationResult AddBarGeometry ( CurveLoop curves )` |
| Method | AddBarGeometry(IList<Curve>) | — | `public RebarFreeFormValidationResult AddBarGeometry ( IList < Curve > curves )` |
| Method | CanAddBarGeometry | — | `public bool CanAddBarGeometry ()` |
| Method | ClearAllAddedBarGeometry | — | `public void ClearAllAddedBarGeometry ()` |
| Method | CreateEndConstraint | — | `public bool CreateEndConstraint ( IList < Reference > targetReferences , bool isConstraintToCover , double offsetValue )` |
| Method | CreateStartConstraint | — | `public bool CreateStartConstraint ( IList < Reference > targetReferences , bool isConstraintToCover , double offsetValue )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetAddedBarGeometry | — | `public IList < Curve > GetAddedBarGeometry ( int barIndex )` |
| Method | GetNumberOfBarGeometry | — | `public int GetNumberOfBarGeometry ()` |
| Method | GetRebarUpdateCurvesData | — | `public RebarUpdateCurvesData GetRebarUpdateCurvesData ()` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |