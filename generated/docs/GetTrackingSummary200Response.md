# GetTrackingSummary200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**TrackingSummary**](TrackingSummary.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.get_tracking_summary200_response import GetTrackingSummary200Response

# TODO update the JSON string below
json = "{}"
# create an instance of GetTrackingSummary200Response from a JSON string
get_tracking_summary200_response_instance = GetTrackingSummary200Response.from_json(json)
# print the JSON string representation of the object
print(GetTrackingSummary200Response.to_json())

# convert the object into a dict
get_tracking_summary200_response_dict = get_tracking_summary200_response_instance.to_dict()
# create an instance of GetTrackingSummary200Response from a dict
get_tracking_summary200_response_from_dict = GetTrackingSummary200Response.from_dict(get_tracking_summary200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


