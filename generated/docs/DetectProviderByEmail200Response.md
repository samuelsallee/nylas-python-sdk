# DetectProviderByEmail200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | ID of the request | [optional] 
**data** | [**AutodetectObject**](AutodetectObject.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.detect_provider_by_email200_response import DetectProviderByEmail200Response

# TODO update the JSON string below
json = "{}"
# create an instance of DetectProviderByEmail200Response from a JSON string
detect_provider_by_email200_response_instance = DetectProviderByEmail200Response.from_json(json)
# print the JSON string representation of the object
print(DetectProviderByEmail200Response.to_json())

# convert the object into a dict
detect_provider_by_email200_response_dict = detect_provider_by_email200_response_instance.to_dict()
# create an instance of DetectProviderByEmail200Response from a dict
detect_provider_by_email200_response_from_dict = DetectProviderByEmail200Response.from_dict(detect_provider_by_email200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


