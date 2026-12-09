# UpdateThreadPayload


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**starred** | **bool** | When &#x60;true&#x60;, indicates that the thread is starred. | [optional] 
**unread** | **bool** | When &#x60;false&#x60;, indicates that all messages in the thread have been read. | [optional] 
**folders** | **List[str]** | The IDs of the folders to apply to the thread. This overwrites all previously assigned folders for all messages in the thread. | [optional] 

## Example

```python
from nylas_python_sdk.models.update_thread_payload import UpdateThreadPayload

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateThreadPayload from a JSON string
update_thread_payload_instance = UpdateThreadPayload.from_json(json)
# print the JSON string representation of the object
print(UpdateThreadPayload.to_json())

# convert the object into a dict
update_thread_payload_dict = update_thread_payload_instance.to_dict()
# create an instance of UpdateThreadPayload from a dict
update_thread_payload_from_dict = UpdateThreadPayload.from_dict(update_thread_payload_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


