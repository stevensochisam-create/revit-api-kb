---
type: RebarCoupler
namespace: Autodesk.Revit.DB.Structure
version: 2026
members: 10
tags: [revit-api, class]
---

# RebarCoupler

`Autodesk.Revit.DB.Structure.RebarCoupler` · Revit 2026 · 10 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | CouplerLinkTwoBars | — | `public bool CouplerLinkTwoBars ()` |
| Method | Create | — | `public static RebarCoupler Create ( Document doc , ElementId typeId , ReinforcementData pFirstData , ReinforcementData pSecondData , out RebarCouplerError error )` |
| Method | GetCoupledReinforcementData | — | `public IList < ReinforcementData > GetCoupledReinforcementData ()` |
| Method | GetCouplerPositionTransform | — | `public Transform GetCouplerPositionTransform ( int couplerPositionIndex )` |
| Method | GetCouplerQuantity | — | `public int GetCouplerQuantity ()` |
| Method | GetPointsForPlacement | — | `public IList < XYZ > GetPointsForPlacement ()` |
| Method | IsUnobscuredInView | — | `public bool IsUnobscuredInView ( View view )` |
| Method | SetUnobscuredInView | — | `public void SetUnobscuredInView ( View view , bool unobscured )` |
| Property | CouplerMark | — | `public string CouplerMark { get ; set ; }` |
| Property | RotationAngle | — | `public double RotationAngle { get ; set ; }` |