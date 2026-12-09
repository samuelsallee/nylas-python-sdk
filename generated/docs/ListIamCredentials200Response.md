# ListIamCredentials200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The ID of the request. | [optional] 
**data** | [**List[Credential]**](Credential.md) |  | [optional] 
**next_cursor** | **str** | The cursor for the next page. Pass it as &#x60;page_token&#x60;. Not included on the last page. | [optional] 

## Example

```python
from nylas_python_sdk.models.list_iam_credentials200_response import ListIamCredentials200Response

# TODO update the JSON string below
json = "{}"
# create an instance of ListIamCredentials200Response from a JSON string
list_iam_credentials200_response_instance = ListIamCredentials200Response.from_json(json)
# print the JSON string representation of the object
print(ListIamCredentials200Response.to_json())

# convert the object into a dict
list_iam_credentials200_response_dict = list_iam_credentials200_response_instance.to_dict()
# create an instance of ListIamCredentials200Response from a dict
list_iam_credentials200_response_from_dict = ListIamCredentials200Response.from_dict(list_iam_credentials200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


