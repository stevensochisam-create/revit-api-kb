---
type: NumberingSchema
namespace: Autodesk.Revit.DB
version: 2026
members: 17
tags: [revit-api, class]
---

# NumberingSchema

`Autodesk.Revit.DB.NumberingSchema` · Revit 2026 · 17 members

| Kind | Member | Since | Signature |
| --- | --- | --- | --- |
| Method | AppendSequence | — | `public void AppendSequence ( string fromPartition , string toPartition )` |
| Method | AssignElementsToSequence | — | `public void AssignElementsToSequence ( ISet < ElementId > elementIds , string partitionName )` |
| Method | ChangeNumber | — | `public IList < ElementId > ChangeNumber ( string partition , int fromNumber , int toNumber )` |
| Method | GetMinimumNumberOfDigits | — | `public static int GetMinimumNumberOfDigits ( Document document )` |
| Method | GetNumberingSchema | — | `public static NumberingSchema GetNumberingSchema ( Document document , NumberingSchemaType schemaType )` |
| Method | GetNumberingSequences | — | `public IList < string > GetNumberingSequences ()` |
| Method | GetNumbers | — | `public IList < IntegerRange > GetNumbers ( string partition )` |
| Method | GetSchemasInDocument | — | `public static ISet < ElementId > GetSchemasInDocument ( Document document )` |
| Method | IsValidPartitionName | — | `public static bool IsValidPartitionName ( string name , out string message )` |
| Method | MergeSequences | — | `public void MergeSequences ( IList < string > sourcePartitions , string newPartition )` |
| Method | MoveSequence | — | `public void MoveSequence ( string fromPartition , string newPartition )` |
| Method | RemoveGaps | — | `public void RemoveGaps ( string partition )` |
| Method | SetMinimumNumberOfDigits | — | `public static void SetMinimumNumberOfDigits ( Document document , int value )` |
| Method | ShiftNumbers | — | `public void ShiftNumbers ( string partition , int firstNumber )` |
| Property | MaximumStartingNumber | — | `public static int MaximumStartingNumber { get ; }` |
| Property | NumberingParameterId | — | `public ElementId NumberingParameterId { get ; }` |
| Property | SchemaType | — | `public NumberingSchemaType SchemaType { get ; }` |