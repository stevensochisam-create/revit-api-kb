---
type: TransmissionData
namespace: Autodesk.Revit.DB
version: 2026
members: 14
tags: [revit-api, class]
---

# TransmissionData

`Autodesk.Revit.DB.TransmissionData` · Revit 2026 · 14 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | TransmissionData | — | `public TransmissionData ( TransmissionData other )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | DocumentIsNotTransmitted | — | `public static bool DocumentIsNotTransmitted ( ModelPath filePath )` |
| Method | GetAllExternalFileReferenceIds | — | `public ICollection < ElementId > GetAllExternalFileReferenceIds ()` |
| Method | GetDesiredReferenceData | — | `public ExternalFileReference GetDesiredReferenceData ( ElementId elemId )` |
| Method | GetLastSavedReferenceData | — | `public ExternalFileReference GetLastSavedReferenceData ( ElementId elemId )` |
| Method | IsDocumentTransmitted | — | `public static bool IsDocumentTransmitted ( ModelPath filePath )` |
| Method | ReadTransmissionData | — | `public static TransmissionData ReadTransmissionData ( ModelPath path )` |
| Method | SetDesiredReferenceData | — | `public void SetDesiredReferenceData ( ElementId elemId , ModelPath path , PathType pathType , bool shouldLoad )` |
| Method | WriteTransmissionData | — | `public static void WriteTransmissionData ( ModelPath path , TransmissionData data )` |
| Property | IsTransmitted | — | `public bool IsTransmitted { get ; set ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | UserData | — | `public string UserData { get ; set ; }` |
| Property | Version | — | `public int Version { get ; }` |