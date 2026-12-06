---
type: RevitLinkType
namespace: Autodesk.Revit.DB
version: 2026
members: 36
tags: [revit-api, class]
---

# RevitLinkType

`Autodesk.Revit.DB.RevitLinkType` · Revit 2026 · 36 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | Create | — | `` |
| Method | Create(Document, ExternalResourceReference, RevitLinkOptions) | — | `public static LinkLoadResult Create ( Document document , ExternalResourceReference resourceReference , RevitLinkOptions options )` |
| Method | Create(Document, ModelPath, RevitLinkOptions) | — | `public static LinkLoadResult Create ( Document document , ModelPath path , RevitLinkOptions options )` |
| Method | CreateFromIFC | — | `` |
| Method | CreateFromIFC(Document, ExternalResourceReference, String, Boolean, RevitLinkOptions) | — | `public static LinkLoadResult CreateFromIFC ( Document document , ExternalResourceReference resourceReference , string revitLinkedFilePath , bool recreateLink , RevitLinkOptions options )` |
| Method | CreateFromIFC(Document, String, String, Boolean, RevitLinkOptions) | — | `public static LinkLoadResult CreateFromIFC ( Document document , string ifcFilePath , string revitLinkedFilePath , bool recreateLink , RevitLinkOptions options )` |
| Method | GetChildIds | — | `public ICollection < ElementId > GetChildIds ()` |
| Method | GetConversionData | — | `public LinkConversionData GetConversionData ()` |
| Method | GetLinkedFileStatus | — | `public LinkedFileStatus GetLinkedFileStatus ()` |
| Method | GetParentId | — | `public ElementId GetParentId ()` |
| Method | GetPhaseMap | — | `public IDictionary < ElementId , ElementId > GetPhaseMap ()` |
| Method | GetRootId | — | `public ElementId GetRootId ()` |
| Method | GetTopLevelLink | — | `` |
| Method | GetTopLevelLink(Document, ExternalResourceReference) | — | `public static ElementId GetTopLevelLink ( Document document , ExternalResourceReference reference )` |
| Method | GetTopLevelLink(Document, ModelPath) | — | `public static ElementId GetTopLevelLink ( Document document , ModelPath path )` |
| Method | HasSaveablePositions | — | `public bool HasSaveablePositions ()` |
| Method | IsFromLocalPath | — | `public bool IsFromLocalPath ()` |
| Method | IsFromRevitServer | — | `public bool IsFromRevitServer ()` |
| Method | IsLoaded | — | `public static bool IsLoaded ( Document document , ElementId typeId )` |
| Method | IsNotLoadedIntoMultipleOpenDocuments | — | `public bool IsNotLoadedIntoMultipleOpenDocuments ()` |
| Method | Load | — | `public LinkLoadResult Load ()` |
| Method | LoadFrom | — | `` |
| Method | LoadFrom(ExternalResourceReference, WorksetConfiguration) | — | `public LinkLoadResult LoadFrom ( ExternalResourceReference resourceReference , WorksetConfiguration config )` |
| Method | LoadFrom(ModelPath, WorksetConfiguration) | — | `public LinkLoadResult LoadFrom ( ModelPath path , WorksetConfiguration config )` |
| Method | Reload | — | `public LinkLoadResult Reload ()` |
| Method | RevertLocalUnloadStatus | — | `public LinkedFileStatus RevertLocalUnloadStatus ()` |
| Method | SavePositions | — | `public bool SavePositions ( ISaveSharedCoordinatesCallback callback )` |
| Method | Unload | — | `public void Unload ( ISaveSharedCoordinatesCallback callback )` |
| Method | UnloadLocally | — | `public bool UnloadLocally ( ISaveSharedCoordinatesCallbackForUnloadLocally callback )` |
| Method | UpdateFromIFC | — | `` |
| Method | UpdateFromIFC(Document, ExternalResourceReference, String, Boolean) | — | `public bool UpdateFromIFC ( Document document , ExternalResourceReference resourceReference , string revitLinkedFilePath , bool recreateLink )` |
| Method | UpdateFromIFC(Document, String, String, Boolean) | — | `public bool UpdateFromIFC ( Document document , string ifcFilePath , string revitLinkedFilePath , bool recreateLink )` |
| Property | AttachmentType | — | `public AttachmentType AttachmentType { get ; set ; }` |
| Property | IsNestedLink | — | `public bool IsNestedLink { get ; }` |
| Property | LocallyUnloaded | — | `public bool LocallyUnloaded { get ; }` |
| Property | PathType | — | `public PathType PathType { get ; set ; }` |