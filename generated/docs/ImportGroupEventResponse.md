# ImportGroupEventResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**imported_events** | **List[str]** | A list of event IDs representing successfully imported group events. This is &#x60;null&#x60; when Nylas imported no events. | [optional] 
**import_failed** | [**List[ImportGroupEventResponseImportFailedInner]**](ImportGroupEventResponseImportFailedInner.md) | A list of group events that Nylas couldn&#39;t import. Nylas omits this field when every event was imported. | [optional] 

## Example

```python
from nylas_python_sdk.models.import_group_event_response import ImportGroupEventResponse

# TODO update the JSON string below
json = "{}"
# create an instance of ImportGroupEventResponse from a JSON string
import_group_event_response_instance = ImportGroupEventResponse.from_json(json)
# print the JSON string representation of the object
print(ImportGroupEventResponse.to_json())

# convert the object into a dict
import_group_event_response_dict = import_group_event_response_instance.to_dict()
# create an instance of ImportGroupEventResponse from a dict
import_group_event_response_from_dict = ImportGroupEventResponse.from_dict(import_group_event_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


