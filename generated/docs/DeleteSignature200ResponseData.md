# DeleteSignature200ResponseData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** | The ID of the deleted signature. | [optional] 
**deleted** | **bool** | When &#x60;true&#x60;, the signature was deleted. | [optional] 

## Example

```python
from nylas_python_sdk.models.delete_signature200_response_data import DeleteSignature200ResponseData

# TODO update the JSON string below
json = "{}"
# create an instance of DeleteSignature200ResponseData from a JSON string
delete_signature200_response_data_instance = DeleteSignature200ResponseData.from_json(json)
# print the JSON string representation of the object
print(DeleteSignature200ResponseData.to_json())

# convert the object into a dict
delete_signature200_response_data_dict = delete_signature200_response_data_instance.to_dict()
# create an instance of DeleteSignature200ResponseData from a dict
delete_signature200_response_data_from_dict = DeleteSignature200ResponseData.from_dict(delete_signature200_response_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


