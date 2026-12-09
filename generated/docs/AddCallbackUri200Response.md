# AddCallbackUri200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | ID of the request | [optional] 
**data** | [**RedirectURIObject**](RedirectURIObject.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.add_callback_uri200_response import AddCallbackUri200Response

# TODO update the JSON string below
json = "{}"
# create an instance of AddCallbackUri200Response from a JSON string
add_callback_uri200_response_instance = AddCallbackUri200Response.from_json(json)
# print the JSON string representation of the object
print(AddCallbackUri200Response.to_json())

# convert the object into a dict
add_callback_uri200_response_dict = add_callback_uri200_response_instance.to_dict()
# create an instance of AddCallbackUri200Response from a dict
add_callback_uri200_response_from_dict = AddCallbackUri200Response.from_dict(add_callback_uri200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


