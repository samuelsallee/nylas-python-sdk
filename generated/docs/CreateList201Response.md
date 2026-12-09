# CreateList201Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | ID of the request. | [optional] 
**data** | [**ListObject**](ListObject.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.create_list201_response import CreateList201Response

# TODO update the JSON string below
json = "{}"
# create an instance of CreateList201Response from a JSON string
create_list201_response_instance = CreateList201Response.from_json(json)
# print the JSON string representation of the object
print(CreateList201Response.to_json())

# convert the object into a dict
create_list201_response_dict = create_list201_response_instance.to_dict()
# create an instance of CreateList201Response from a dict
create_list201_response_from_dict = CreateList201Response.from_dict(create_list201_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


