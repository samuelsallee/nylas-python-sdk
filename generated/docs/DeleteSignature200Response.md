# DeleteSignature200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | 
**data** | [**DeleteSignature200ResponseData**](DeleteSignature200ResponseData.md) |  | 

## Example

```python
from nylas_python_sdk.models.delete_signature200_response import DeleteSignature200Response

# TODO update the JSON string below
json = "{}"
# create an instance of DeleteSignature200Response from a JSON string
delete_signature200_response_instance = DeleteSignature200Response.from_json(json)
# print the JSON string representation of the object
print(DeleteSignature200Response.to_json())

# convert the object into a dict
delete_signature200_response_dict = delete_signature200_response_instance.to_dict()
# create an instance of DeleteSignature200Response from a dict
delete_signature200_response_from_dict = DeleteSignature200Response.from_dict(delete_signature200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


