---
type: FluidType
namespace: Autodesk.Revit.DB.Plumbing
version: 2026
members: 12
tags: [revit-api, class]
---

# FluidType

`Autodesk.Revit.DB.Plumbing.FluidType` · Revit 2026 · 12 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AddTemperature | — | `public void AddTemperature ( FluidTemperature fluidTemperature )` |
| Method | ClearAllTemperatures | — | `public void ClearAllTemperatures ()` |
| Method | Create | — | `` |
| Method | Create(Document, String) | — | `public static FluidType Create ( Document document , string fluidTypeName )` |
| Method | Create(Document, String, FluidType) | — | `public static FluidType Create ( Document document , string fluidTypeName , FluidType basedOnFluidType )` |
| Method | GetBasicIEnumerator | — | `internal virtual IEnumerator GetBasicIEnumerator ()` |
| Method | GetEnumerator | — | `public virtual IEnumerator < FluidTemperature > GetEnumerator ()` |
| Method | GetFluidTemperatureSetIterator | — | `public FluidTemperatureSetIterator GetFluidTemperatureSetIterator ()` |
| Method | GetFluidType | — | `public static FluidType GetFluidType ( Document document , string fluidTypeName )` |
| Method | GetTemperature | — | `public FluidTemperature GetTemperature ( double temperature )` |
| Method | IsFluidInUse | — | `public static bool IsFluidInUse ( Document document , ElementId fluidId )` |
| Method | RemoveTemperature | — | `public void RemoveTemperature ( double temperature )` |