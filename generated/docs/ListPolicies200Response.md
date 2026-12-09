# ListPolicies200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | ID of the request. | [optional] 
**data** | [**List[PolicyObject]**](PolicyObject.md) |  | [optional] 
**next_cursor** | **str** | A token to use for paginating through results. Present when the page contains results, including the last page. Pass this value as &#x60;page_token&#x60; in the next request, and stop paging when a request returns an empty &#x60;data&#x60; array. | [optional] 

## Example

```python
from nylas_python_sdk.models.list_policies200_response import ListPolicies200Response

# TODO update the JSON string below
json = "{}"
# create an instance of ListPolicies200Response from a JSON string
list_policies200_response_instance = ListPolicies200Response.from_json(json)
# print the JSON string representation of the object
print(ListPolicies200Response.to_json())

# convert the object into a dict
list_policies200_response_dict = list_policies200_response_instance.to_dict()
# create an instance of ListPolicies200Response from a dict
list_policies200_response_from_dict = ListPolicies200Response.from_dict(list_policies200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


