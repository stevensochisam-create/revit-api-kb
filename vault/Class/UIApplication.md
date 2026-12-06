---
type: UIApplication
namespace: Autodesk.Revit.UI
version: 2026
members: 52
tags: [revit-api, class]
---

# UIApplication

`Autodesk.Revit.UI.UIApplication` · Revit 2026 · 52 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Constructor | UIApplication | — | `public UIApplication ( Application revitApp )` |
| Event | ApplicationClosing | — | `public event EventHandler < ApplicationClosingEventArgs > ApplicationClosing` |
| Event | DialogBoxShowing | — | `public event EventHandler < DialogBoxShowingEventArgs > DialogBoxShowing` |
| Event | DisplayingOptionsDialog | — | `public event EventHandler < DisplayingOptionsDialogEventArgs > DisplayingOptionsDialog` |
| Event | DockableFrameFocusChanged | — | `public event EventHandler < DockableFrameFocusChangedEventArgs > DockableFrameFocusChanged` |
| Event | DockableFrameVisibilityChanged | — | `public event EventHandler < DockableFrameVisibilityChangedEventArgs > DockableFrameVisibilityChanged` |
| Event | FabricationPartBrowserChanged | — | `public event EventHandler < FabricationPartBrowserChangedEventArgs > FabricationPartBrowserChanged` |
| Event | FormulaEditing | — | `public event EventHandler < FormulaEditingEventArgs > FormulaEditing` |
| Event | Idling | — | `public event EventHandler < IdlingEventArgs > Idling` |
| Event | MacroUpdated | — | `public event EventHandler < MacroUpdatedEventArgs > MacroUpdated` |
| Event | SelectionChanged | — | `public event EventHandler < SelectionChangedEventArgs > SelectionChanged` |
| Event | ThemeChanged | — | `public event EventHandler < ThemeChangedEventArgs > ThemeChanged` |
| Event | TransferredProjectStandards | — | `public event EventHandler < TransferredProjectStandardsEventArgs > TransferredProjectStandards` |
| Event | TransferringProjectStandards | — | `public event EventHandler < TransferringProjectStandardsEventArgs > TransferringProjectStandards` |
| Event | ViewActivated | — | `public event EventHandler < ViewActivatedEventArgs > ViewActivated` |
| Event | ViewActivating | — | `public event EventHandler < ViewActivatingEventArgs > ViewActivating` |
| Method | CanPostCommand | — | `public bool CanPostCommand ( RevitCommandId commandId )` |
| Method | CreateAddInCommandBinding | — | `public AddInCommandBinding CreateAddInCommandBinding ( RevitCommandId revitCommandId )` |
| Method | CreateRibbonPanel | — | `` |
| Method | CreateRibbonPanel(String) | — | `public virtual RibbonPanel CreateRibbonPanel ( string panelName )` |
| Method | CreateRibbonPanel(String, String) | — | `public virtual RibbonPanel CreateRibbonPanel ( string tabName , string panelName )` |
| Method | CreateRibbonPanel(Tab, String) | — | `public virtual RibbonPanel CreateRibbonPanel ( Tab tab , string panelName )` |
| Method | CreateRibbonTab | — | `public virtual void CreateRibbonTab ( string tabName )` |
| Method | Dispose | — | `public void Dispose ()` |
| Method | DoDragDrop | — | `` |
| Method | DoDragDrop(ICollection<String>) | — | `public static void DoDragDrop ( ICollection < string > dropData )` |
| Method | DoDragDrop(Object, IDropHandler) | — | `public static void DoDragDrop ( Object dropData , IDropHandler handler )` |
| Method | GetDockablePane | — | `public DockablePane GetDockablePane ( DockablePaneId id )` |
| Method | GetRibbonPanels | — | `` |
| Method | GetRibbonPanels | — | `public virtual List < RibbonPanel > GetRibbonPanels ()` |
| Method | GetRibbonPanels(String) | — | `public virtual List < RibbonPanel > GetRibbonPanels ( string tabName )` |
| Method | GetRibbonPanels(Tab) | — | `public virtual List < RibbonPanel > GetRibbonPanels ( Tab tab )` |
| Method | LoadAddIn | — | `public void LoadAddIn ( string fileName )` |
| Method | LoadPackageContents | — | `public void LoadPackageContents ( string packageContentsPath )` |
| Method | OpenAndActivateDocument | — | `` |
| Method | OpenAndActivateDocument(ModelPath, OpenOptions, Boolean) | — | `public UIDocument OpenAndActivateDocument ( ModelPath modelPath , OpenOptions openOptions , bool detachAndPrompt )` |
| Method | OpenAndActivateDocument(ModelPath, OpenOptions, Boolean, IOpenFromCloudCallback) | — | `public UIDocument OpenAndActivateDocument ( ModelPath modelPath , OpenOptions openOptions , bool detachAndPrompt , IOpenFromCloudCallback openFromCloudCallback )` |
| Method | OpenAndActivateDocument(String) | — | `public UIDocument OpenAndActivateDocument ( string fileName )` |
| Method | PostCommand | — | `public void PostCommand ( RevitCommandId commandId )` |
| Method | RegisterContextMenu | — | `public void RegisterContextMenu ( string fullClassName , IContextMenuCreator creator )` |
| Method | RegisterDockablePane | — | `public void RegisterDockablePane ( DockablePaneId id , string title , IDockablePaneProvider provider )` |
| Method | RemoveAddInCommandBinding | — | `public void RemoveAddInCommandBinding ( RevitCommandId revitCommandId )` |
| Property | ActiveAddInId | — | `public AddInId ActiveAddInId { get ; }` |
| Property | ActiveUIDocument | — | `public virtual UIDocument ActiveUIDocument { get ; }` |
| Property | Application | — | `public Application Application { get ; }` |
| Property | DrawingAreaExtents | — | `public virtual Rectangle DrawingAreaExtents { get ; }` |
| Property | IsValidObject | — | `public bool IsValidObject { get ; }` |
| Property | IsViewerModeActive | — | `public bool IsViewerModeActive { get ; }` |
| Property | LoadedApplications | — | `public virtual ExternalApplicationArray LoadedApplications { get ; }` |
| Property | MainWindowExtents | — | `public virtual Rectangle MainWindowExtents { get ; }` |
| Property | MainWindowHandle | — | `public virtual IntPtr MainWindowHandle { get ; }` |
| Property | ProductIsRS | — | `public bool ProductIsRS { get ; }` |