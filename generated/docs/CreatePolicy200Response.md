# CreatePolicy200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | ID of the request. | [optional] 
**data** | [**PolicyObject**](PolicyObject.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.create_policy200_response import CreatePolicy200Response

# TODO update the JSON string below
json = "{}"
# create an instance of CreatePolicy200Response from a JSON string
create_policy200_response_instance = CreatePolicy200Response.from_json(json)
# print the JSON string representation of the object
print(CreatePolicy200Response.to_json())

# convert the object into a dict
create_policy200_response_dict = create_policy200_response_instance.to_dict()
# create an instance of CreatePolicy200Response from a dict
create_policy200_response_from_dict = CreatePolicy200Response.from_dict(create_policy200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


