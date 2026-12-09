# ImportGroupEventResponseImportFailedInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**event_id** | **str** | The group event ID. | [optional] 
**reason** | **str** | The reason the event wasn&#39;t imported. | [optional] 

## Example

```python
from nylas_python_sdk.models.import_group_event_response_import_failed_inner import ImportGroupEventResponseImportFailedInner

# TODO update the JSON string below
json = "{}"
# create an instance of ImportGroupEventResponseImportFailedInner from a JSON string
import_group_event_response_import_failed_inner_instance = ImportGroupEventResponseImportFailedInner.from_json(json)
# print the JSON string representation of the object
print(ImportGroupEventResponseImportFailedInner.to_json())

# convert the object into a dict
import_group_event_response_import_failed_inner_dict = import_group_event_response_import_failed_inner_instance.to_dict()
# create an instance of ImportGroupEventResponseImportFailedInner from a dict
import_group_event_response_import_failed_inner_from_dict = ImportGroupEventResponseImportFailedInner.from_dict(import_group_event_response_import_failed_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


