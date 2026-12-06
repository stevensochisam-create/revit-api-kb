---
type: TaskDialog
namespace: Autodesk.Revit.UI
version: 2026
members: 26
tags: [revit-api, class]
---

# TaskDialog

`Autodesk.Revit.UI.TaskDialog` · Revit 2026 · 26 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | TaskDialog | — | `public TaskDialog ( string title )` |
| Method | AddCommandLink | — | `` |
| Method | AddCommandLink(TaskDialogCommandLinkId, String) | — | `public void AddCommandLink ( TaskDialogCommandLinkId id , string mainContent )` |
| Method | AddCommandLink(TaskDialogCommandLinkId, String, String) | — | `public void AddCommandLink ( TaskDialogCommandLinkId id , string mainContent , string supportingContent )` |
| Method | EnableDoNotShowAgain | — | `public void EnableDoNotShowAgain ( string dialogId , bool enableDoNotShow , string doNotShowText )` |
| Method | Show | — | `` |
| Method | Show | — | `public TaskDialogResult Show ()` |
| Method | Show(String, String) | — | `public static TaskDialogResult Show ( string title , string mainInstruction )` |
| Method | Show(String, String, TaskDialogCommonButtons) | — | `public static TaskDialogResult Show ( string title , string mainInstruction , TaskDialogCommonButtons buttons )` |
| Method | Show(String, String, TaskDialogCommonButtons, TaskDialogResult) | — | `public static TaskDialogResult Show ( string title , string mainInstruction , TaskDialogCommonButtons buttons , TaskDialogResult defaultButton )` |
| Method | WasExtraCheckBoxChecked | — | `public bool WasExtraCheckBoxChecked ()` |
| Method | WasVerificationChecked | — | `public bool WasVerificationChecked ()` |
| Property | AllowCancellation | — | `public bool AllowCancellation { get ; set ; }` |
| Property | CommonButtons | — | `public TaskDialogCommonButtons CommonButtons { get ; set ; }` |
| Property | DefaultButton | — | `public TaskDialogResult DefaultButton { get ; set ; }` |
| Property | EnableMarqueeProgressBar | — | `public bool EnableMarqueeProgressBar { get ; set ; }` |
| Property | ExpandedContent | — | `public string ExpandedContent { get ; set ; }` |
| Property | ExtraCheckBoxText | — | `public string ExtraCheckBoxText { get ; set ; }` |
| Property | FooterText | — | `public string FooterText { get ; set ; }` |
| Property | Id | — | `public string Id { get ; set ; }` |
| Property | MainContent | — | `public string MainContent { get ; set ; }` |
| Property | MainIcon | — | `public TaskDialogIcon MainIcon { get ; set ; }` |
| Property | MainInstruction | — | `public string MainInstruction { get ; set ; }` |
| Property | Title | — | `public string Title { get ; set ; }` |
| Property | TitleAutoPrefix | — | `public bool TitleAutoPrefix { get ; set ; }` |
| Property | VerificationText | — | `public string VerificationText { get ; set ; }` |