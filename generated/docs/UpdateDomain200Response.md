# UpdateDomain200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | ID of the request. | [optional] 
**data** | [**UpdateDomain200ResponseData**](UpdateDomain200ResponseData.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.update_domain200_response import UpdateDomain200Response

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateDomain200Response from a JSON string
update_domain200_response_instance = UpdateDomain200Response.from_json(json)
# print the JSON string representation of the object
print(UpdateDomain200Response.to_json())

# convert the object into a dict
update_domain200_response_dict = update_domain200_response_instance.to_dict()
# create an instance of UpdateDomain200Response from a dict
update_domain200_response_from_dict = UpdateDomain200Response.from_dict(update_domain200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


