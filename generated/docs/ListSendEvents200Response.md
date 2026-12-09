# ListSendEvents200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**List[SendEvent]**](SendEvent.md) |  | [optional] 
**next_cursor** | **str** | A cursor pointing to the next page of results. Left out when there are no more results. | [optional] 

## Example

```python
from nylas_python_sdk.models.list_send_events200_response import ListSendEvents200Response

# TODO update the JSON string below
json = "{}"
# create an instance of ListSendEvents200Response from a JSON string
list_send_events200_response_instance = ListSendEvents200Response.from_json(json)
# print the JSON string representation of the object
print(ListSendEvents200Response.to_json())

# convert the object into a dict
list_send_events200_response_dict = list_send_events200_response_instance.to_dict()
# create an instance of ListSendEvents200Response from a dict
list_send_events200_response_from_dict = ListSendEvents200Response.from_dict(list_send_events200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


