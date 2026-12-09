# DetectProviderByEmail400Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | ID of the request | [optional] 
**success** | **bool** | Nylas returns &#x60;false&#x60; when the request has no &#x60;Authorization&#x60; header and no &#x60;client_id&#x60;. | [optional] 
**error** | [**DetectProviderByEmail400ResponseError**](DetectProviderByEmail400ResponseError.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.detect_provider_by_email400_response import DetectProviderByEmail400Response

# TODO update the JSON string below
json = "{}"
# create an instance of DetectProviderByEmail400Response from a JSON string
detect_provider_by_email400_response_instance = DetectProviderByEmail400Response.from_json(json)
# print the JSON string representation of the object
print(DetectProviderByEmail400Response.to_json())

# convert the object into a dict
detect_provider_by_email400_response_dict = detect_provider_by_email400_response_instance.to_dict()
# create an instance of DetectProviderByEmail400Response from a dict
detect_provider_by_email400_response_from_dict = DetectProviderByEmail400Response.from_dict(detect_provider_by_email400_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


