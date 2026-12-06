---
type: PanelScheduleView
namespace: Autodesk.Revit.DB.Electrical
version: 2026
members: 45
tags: [revit-api, class]
---

# PanelScheduleView

`Autodesk.Revit.DB.Electrical.PanelScheduleView` · Revit 2026 · 45 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AddSpace | — | `public void AddSpace ( int nRow , int nCol )` |
| Method | AddSpare | — | `public void AddSpare ( int nRow , int nCol )` |
| Method | CanMoveSlotTo | — | `public bool CanMoveSlotTo ( int nMovingRow , int nMovingCol , int nToRow , int nToCol )` |
| Method | CreateInstanceView | — | `` |
| Method | CreateInstanceView(Document, ElementId) | — | `public static PanelScheduleView CreateInstanceView ( Document ADoc , ElementId panelId )` |
| Method | CreateInstanceView(Document, ElementId, ElementId) | — | `public static PanelScheduleView CreateInstanceView ( Document ADoc , ElementId templateId , ElementId panelId )` |
| Method | GenerateInstanceFromTemplate | — | `public void GenerateInstanceFromTemplate ( ElementId templateId )` |
| Method | GetApparentPhaseValue | — | `public double GetApparentPhaseValue ( ElementId circuitId , ElementId apparentLoadParam )` |
| Method | GetCellsBySlotNumber | — | `public void GetCellsBySlotNumber ( int nSlotNumber , out IList < int > RowArr , out IList < int > ColArr )` |
| Method | GetCircuitByCell | — | `public ElectricalSystem GetCircuitByCell ( int nRow , int nCol )` |
| Method | GetCircuitIdByCell | — | `public ElementId GetCircuitIdByCell ( int nRow , int nCol )` |
| Method | GetCombinedParamValue | — | `public string GetCombinedParamValue ( SectionType sectionType , int nRow , int nCol )` |
| Method | GetLoadClassificationConnectedCurrent | — | `public string GetLoadClassificationConnectedCurrent ( int nRow , int nCol )` |
| Method | GetLoadClassificationConnectedLoad | — | `public string GetLoadClassificationConnectedLoad ( int nRow , int nCol )` |
| Method | GetLoadClassificationDemandCurrent | — | `public string GetLoadClassificationDemandCurrent ( int nRow , int nCol )` |
| Method | GetLoadClassificationDemandFactor | — | `public string GetLoadClassificationDemandFactor ( int nRow , int nCol )` |
| Method | GetLoadClassificationDemandLoad | — | `public string GetLoadClassificationDemandLoad ( int nRow , int nCol )` |
| Method | GetLoadClassificationId | — | `public ElementId GetLoadClassificationId ( int nRow )` |
| Method | GetLoadClassificationName | — | `public string GetLoadClassificationName ( int nRow , int nCol )` |
| Method | GetLoadClassificationParamValue | — | `public string GetLoadClassificationParamValue ( ElementId parameterId , int nRow , int nCol )` |
| Method | GetPanel | — | `public ElementId GetPanel ()` |
| Method | GetParamValue | — | `public string GetParamValue ( SectionType sectionType , int nRow , int nCol )` |
| Method | GetSectionData | — | `public TableSectionData GetSectionData ( SectionType sectionType )` |
| Method | GetSlotNumberByCell | — | `public int GetSlotNumberByCell ( int nRow , int nCol )` |
| Method | GetSpareCurrentValue | — | `public double GetSpareCurrentValue ( int row , int column , ElementId idCurrentParameter )` |
| Method | GetSpareLoadValue | — | `public double GetSpareLoadValue ( int row , int column , ElementId idLoadParameter )` |
| Method | GetTableData | — | `public PanelScheduleData GetTableData ()` |
| Method | GetTemplate | — | `public ElementId GetTemplate ()` |
| Method | IsCellInPhaseLoads | — | `public bool IsCellInPhaseLoads ( int nRow , int nCol )` |
| Method | IsColumnInLoadSummary | — | `public bool IsColumnInLoadSummary ( int nCol )` |
| Method | IsPanelScheduleTemplate | — | `public bool IsPanelScheduleTemplate ()` |
| Method | IsRowInCircuitTable | — | `public bool IsRowInCircuitTable ( int nRow )` |
| Method | IsSlotGrouped | — | `public int IsSlotGrouped ( int nRow , int nCol )` |
| Method | IsSlotLocked | — | `public bool IsSlotLocked ( int nRow , int nCol )` |
| Method | IsSpace | — | `public bool IsSpace ( int nRow , int nCol )` |
| Method | IsSpare | — | `public bool IsSpare ( int nRow , int nCol )` |
| Method | MoveSlotTo | — | `public void MoveSlotTo ( int nMovingRow , int nMovingCol , int nToRow , int nToCol )` |
| Method | RemoveSpace | — | `public void RemoveSpace ( int nRow , int nCol )` |
| Method | RemoveSpare | — | `public void RemoveSpare ( int nRow , int nCol )` |
| Method | RenumberIndexes | — | `public void RenumberIndexes ()` |
| Method | SetLockSlot | — | `public void SetLockSlot ( int nRow , int nCol , bool bLock )` |
| Method | SetParamValue | — | `public bool SetParamValue ( SectionType sectionType , int nRow , int nCol , string sValue )` |
| Method | SetSpareCurrentValue | — | `public void SetSpareCurrentValue ( int row , int column , ElementId idCurrentParameter , double value )` |
| Method | SetSpareLoadValue | — | `public void SetSpareLoadValue ( int row , int column , ElementId idLoadParameter , double value )` |
| Method | SwitchPhases | — | `public void SwitchPhases ( int nRow , int nCol )` |