---
type: IFCExtrusionData
namespace: Autodesk.Revit.DB.IFC
version: 2026
members: 11
tags: [revit-api, class]
---

# IFCExtrusionData

`Autodesk.Revit.DB.IFC.IFCExtrusionData` · Revit 2026 · 11 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | IFCExtrusionData | — | `public IFCExtrusionData ()` |
| Method | AddLoop | — | `public void AddLoop ( CurveLoop pLoop )` |
| Method | ClearLoops | — | `public void ClearLoops ()` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetLoops | — | `public IList < CurveLoop > GetLoops ()` |
| Method | IsValid | — | `public bool IsValid ()` |
| Method | RemoveLoopAt | — | `public void RemoveLoopAt ( int index )` |
| Property | ExtrusionBasis | — | `public IFCExtrusionBasis ExtrusionBasis { get ; set ; }` |
| Property | ExtrusionDirection | — | `public XYZ ExtrusionDirection { get ; set ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | ScaledExtrusionLength | — | `public double ScaledExtrusionLength { get ; set ; }` |