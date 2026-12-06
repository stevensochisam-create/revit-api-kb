---
type: ColumnAttachment
namespace: Autodesk.Revit.DB
version: 2026
members: 19
tags: [revit-api, class]
---

# ColumnAttachment

`Autodesk.Revit.DB.ColumnAttachment` · Revit 2026 · 19 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AddColumnAttachment | — | `public static void AddColumnAttachment ( Document doc , FamilyInstance column , Element target , int baseOrTop , ColumnAttachmentCutStyle cutColumnStyle , ColumnAttachmentJustification justification , double attachOffset` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | GetColumnAttachment | — | `` |
| Method | GetColumnAttachment(FamilyInstance, ElementId) | — | `public static ColumnAttachment GetColumnAttachment ( FamilyInstance column , ElementId targetId )` |
| Method | GetColumnAttachment(FamilyInstance, Int32) | — | `public static ColumnAttachment GetColumnAttachment ( FamilyInstance column , int baseOrTop )` |
| Method | IsValidColumn | — | `public static bool IsValidColumn ( FamilyInstance familyInstance )` |
| Method | IsValidTarget | — | `` |
| Method | IsValidTarget(Boolean, Element) | — | `public static bool IsValidTarget ( bool forSlantedColumn , Element target )` |
| Method | IsValidTarget(FamilyInstance, Element) | — | `public static bool IsValidTarget ( FamilyInstance column , Element target )` |
| Method | RemoveColumnAttachment | — | `` |
| Method | RemoveColumnAttachment(FamilyInstance, ElementId) | — | `public static void RemoveColumnAttachment ( FamilyInstance column , ElementId targetId )` |
| Method | RemoveColumnAttachment(FamilyInstance, Int32) | — | `public static void RemoveColumnAttachment ( FamilyInstance column , int baseOrTop )` |
| Method | SetJustification | — | `public void SetJustification ( ColumnAttachmentJustification justification )` |
| Property | AttachOffset | — | `public double AttachOffset { get ; set ; }` |
| Property | BaseOrTop | — | `public int BaseOrTop { get ; }` |
| Property | CutStyle | — | `public ColumnAttachmentCutStyle CutStyle { get ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | Justification | — | `public ColumnAttachmentJustification Justification { get ; }` |
| Property | TargetId | — | `public ElementId TargetId { get ; }` |