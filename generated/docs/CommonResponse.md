# CommonResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | **str** | The response object. | [optional] 

## Example

```python
from nylas_python_sdk.models.common_response import CommonResponse

# TODO update the JSON string below
json = "{}"
# create an instance of CommonResponse from a JSON string
common_response_instance = CommonResponse.from_json(json)
# print the JSON string representation of the object
print(CommonResponse.to_json())

# convert the object into a dict
common_response_dict = common_response_instance.to_dict()
# create an instance of CommonResponse from a dict
common_response_from_dict = CommonResponse.from_dict(common_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


