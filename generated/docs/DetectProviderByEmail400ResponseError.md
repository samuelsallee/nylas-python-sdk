# DetectProviderByEmail400ResponseError

Error object

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | Type of error | [optional] 
**message** | **str** | Informative error message | [optional] 

## Example

```python
from nylas_python_sdk.models.detect_provider_by_email400_response_error import DetectProviderByEmail400ResponseError

# TODO update the JSON string below
json = "{}"
# create an instance of DetectProviderByEmail400ResponseError from a JSON string
detect_provider_by_email400_response_error_instance = DetectProviderByEmail400ResponseError.from_json(json)
# print the JSON string representation of the object
print(DetectProviderByEmail400ResponseError.to_json())

# convert the object into a dict
detect_provider_by_email400_response_error_dict = detect_provider_by_email400_response_error_instance.to_dict()
# create an instance of DetectProviderByEmail400ResponseError from a dict
detect_provider_by_email400_response_error_from_dict = DetectProviderByEmail400ResponseError.from_dict(detect_provider_by_email400_response_error_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


