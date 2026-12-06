---
type: ControlledApplication
namespace: Autodesk.Revit.ApplicationServices
version: 2026
members: 57
tags: [revit-api, class]
---

# ControlledApplication

`Autodesk.Revit.ApplicationServices.ControlledApplication` · Revit 2026 · 57 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Event | ApplicationInitialized | — | `public event EventHandler < ApplicationInitializedEventArgs > ApplicationInitialized` |
| Event | DocumentChanged | — | `public event EventHandler < DocumentChangedEventArgs > DocumentChanged` |
| Event | DocumentClosed | — | `public event EventHandler < DocumentClosedEventArgs > DocumentClosed` |
| Event | DocumentClosing | — | `public event EventHandler < DocumentClosingEventArgs > DocumentClosing` |
| Event | DocumentCreated | — | `public event EventHandler < DocumentCreatedEventArgs > DocumentCreated` |
| Event | DocumentCreating | — | `public event EventHandler < DocumentCreatingEventArgs > DocumentCreating` |
| Event | DocumentOpened | — | `public event EventHandler < DocumentOpenedEventArgs > DocumentOpened` |
| Event | DocumentOpening | — | `public event EventHandler < DocumentOpeningEventArgs > DocumentOpening` |
| Event | DocumentPrinted | — | `public event EventHandler < DocumentPrintedEventArgs > DocumentPrinted` |
| Event | DocumentPrinting | — | `public event EventHandler < DocumentPrintingEventArgs > DocumentPrinting` |
| Event | DocumentReloadedLatest | — | `public event EventHandler < DocumentReloadedLatestEventArgs > DocumentReloadedLatest` |
| Event | DocumentReloadingLatest | — | `public event EventHandler < DocumentReloadingLatestEventArgs > DocumentReloadingLatest` |
| Event | DocumentSaved | — | `public event EventHandler < DocumentSavedEventArgs > DocumentSaved` |
| Event | DocumentSavedAs | — | `public event EventHandler < DocumentSavedAsEventArgs > DocumentSavedAs` |
| Event | DocumentSaving | — | `public event EventHandler < DocumentSavingEventArgs > DocumentSaving` |
| Event | DocumentSavingAs | — | `public event EventHandler < DocumentSavingAsEventArgs > DocumentSavingAs` |
| Event | DocumentSynchronizedWithCentral | — | `public event EventHandler < DocumentSynchronizedWithCentralEventArgs > DocumentSynchronizedWithCentral` |
| Event | DocumentSynchronizingWithCentral | — | `public event EventHandler < DocumentSynchronizingWithCentralEventArgs > DocumentSynchronizingWithCentral` |
| Event | ElementTypeDuplicated | — | `public event EventHandler < ElementTypeDuplicatedEventArgs > ElementTypeDuplicated` |
| Event | ElementTypeDuplicating | — | `public event EventHandler < ElementTypeDuplicatingEventArgs > ElementTypeDuplicating` |
| Event | FailuresProcessing | — | `public event EventHandler < FailuresProcessingEventArgs > FailuresProcessing` |
| Event | FamilyLoadedIntoDocument | — | `public event EventHandler < FamilyLoadedIntoDocumentEventArgs > FamilyLoadedIntoDocument` |
| Event | FamilyLoadingIntoDocument | — | `public event EventHandler < FamilyLoadingIntoDocumentEventArgs > FamilyLoadingIntoDocument` |
| Event | FileExported | — | `public event EventHandler < FileExportedEventArgs > FileExported` |
| Event | FileExporting | — | `public event EventHandler < FileExportingEventArgs > FileExporting` |
| Event | FileImported | — | `public event EventHandler < FileImportedEventArgs > FileImported` |
| Event | FileImporting | — | `public event EventHandler < FileImportingEventArgs > FileImporting` |
| Event | LinkedResourceOpened | — | `public event EventHandler < LinkedResourceOpenedEventArgs > LinkedResourceOpened` |
| Event | LinkedResourceOpening | — | `public event EventHandler < LinkedResourceOpeningEventArgs > LinkedResourceOpening` |
| Event | ProgressChanged | — | `public event EventHandler < ProgressChangedEventArgs > ProgressChanged` |
| Event | ViewPrinted | — | `public event EventHandler < ViewPrintedEventArgs > ViewPrinted` |
| Event | ViewPrinting | — | `public event EventHandler < ViewPrintingEventArgs > ViewPrinting` |
| Event | WorksharedOperationProgressChanged | — | `public event EventHandler < WorksharedOperationProgressChangedEventArgs > WorksharedOperationProgressChanged` |
| Method | GetFailureDefinitionRegistry | — | `public static FailureDefinitionRegistry GetFailureDefinitionRegistry ()` |
| Method | GetLibraryPaths | — | `public IDictionary < string , string > GetLibraryPaths ()` |
| Method | IsJournalPlaying | — | `public bool IsJournalPlaying ()` |
| Method | OpenSharedParameterFile | — | `public DefinitionFile OpenSharedParameterFile ()` |
| Method | RegisterFailuresProcessor | — | `public static void RegisterFailuresProcessor ( IFailuresProcessor processor )` |
| Method | SetLibraryPaths | — | `public void SetLibraryPaths ( IDictionary < string , string > paths )` |
| Method | WriteJournalComment | — | `public void WriteJournalComment ( string comment , bool timeStamp )` |
| Property | ActiveAddInId | — | `public AddInId ActiveAddInId { get ; }` |
| Property | AllUsersAddinsLocation | — | `public string AllUsersAddinsLocation { get ; }` |
| Property | Cities | — | `public CitySet Cities { get ; }` |
| Property | Create | — | `public Application Create { get ; }` |
| Property | CurrentUserAddinsLocation | — | `public string CurrentUserAddinsLocation { get ; }` |
| Property | CurrentUsersAddinsDataFolderPath | — | `public string CurrentUsersAddinsDataFolderPath { get ; }` |
| Property | CurrentUsersDataFolderPath | — | `public string CurrentUsersDataFolderPath { get ; }` |
| Property | IsLateAddinLoading | — | `public bool IsLateAddinLoading { get ; }` |
| Property | Language | — | `public LanguageType Language { get ; }` |
| Property | Product | — | `public ProductType Product { get ; }` |
| Property | RecordingJournalFilename | — | `public string RecordingJournalFilename { get ; }` |
| Property | SharedComponentsLocation | — | `public string SharedComponentsLocation { get ; }` |
| Property | SharedParametersFilename | — | `public string SharedParametersFilename { get ; set ; }` |
| Property | SubVersionNumber | — | `public string SubVersionNumber { get ; }` |
| Property | VersionBuild | — | `public string VersionBuild { get ; }` |
| Property | VersionName | — | `public string VersionName { get ; }` |
| Property | VersionNumber | — | `public string VersionNumber { get ; }` |