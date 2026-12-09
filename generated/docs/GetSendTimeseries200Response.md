# GetSendTimeseries200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**SendTimeseries**](SendTimeseries.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.get_send_timeseries200_response import GetSendTimeseries200Response

# TODO update the JSON string below
json = "{}"
# create an instance of GetSendTimeseries200Response from a JSON string
get_send_timeseries200_response_instance = GetSendTimeseries200Response.from_json(json)
# print the JSON string representation of the object
print(GetSendTimeseries200Response.to_json())

# convert the object into a dict
get_send_timeseries200_response_dict = get_send_timeseries200_response_instance.to_dict()
# create an instance of GetSendTimeseries200Response from a dict
get_send_timeseries200_response_from_dict = GetSendTimeseries200Response.from_dict(get_send_timeseries200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


