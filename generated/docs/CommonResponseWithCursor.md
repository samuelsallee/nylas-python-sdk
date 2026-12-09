# CommonResponseWithCursor


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | **List[str]** | The list of objects returned by the request. | [optional] 
**next_cursor** | **str** | A cursor pointing to the next page of results for the request. | [optional] 

## Example

```python
from nylas_python_sdk.models.common_response_with_cursor import CommonResponseWithCursor

# TODO update the JSON string below
json = "{}"
# create an instance of CommonResponseWithCursor from a JSON string
common_response_with_cursor_instance = CommonResponseWithCursor.from_json(json)
# print the JSON string representation of the object
print(CommonResponseWithCursor.to_json())

# convert the object into a dict
common_response_with_cursor_dict = common_response_with_cursor_instance.to_dict()
# create an instance of CommonResponseWithCursor from a dict
common_response_with_cursor_from_dict = CommonResponseWithCursor.from_dict(common_response_with_cursor_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


