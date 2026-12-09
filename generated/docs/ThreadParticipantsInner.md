# ThreadParticipantsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**email** | **str** |  | [optional] 
**name** | **str** |  | [optional] 

## Example

```python
from nylas_python_sdk.models.thread_participants_inner import ThreadParticipantsInner

# TODO update the JSON string below
json = "{}"
# create an instance of ThreadParticipantsInner from a JSON string
thread_participants_inner_instance = ThreadParticipantsInner.from_json(json)
# print the JSON string representation of the object
print(ThreadParticipantsInner.to_json())

# convert the object into a dict
thread_participants_inner_dict = thread_participants_inner_instance.to_dict()
# create an instance of ThreadParticipantsInner from a dict
thread_participants_inner_from_dict = ThreadParticipantsInner.from_dict(thread_participants_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


