# ListDomains200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | ID of the request. | [optional] 
**data** | [**List[DomainObject]**](DomainObject.md) | The domains on this page. This is &#x60;null&#x60; when no domains match. | [optional] 
**next_cursor** | **str** | The cursor for the next page. Pass it as &#x60;page_token&#x60;. Included on every page that returns domains. | [optional] 

## Example

```python
from nylas_python_sdk.models.list_domains200_response import ListDomains200Response

# TODO update the JSON string below
json = "{}"
# create an instance of ListDomains200Response from a JSON string
list_domains200_response_instance = ListDomains200Response.from_json(json)
# print the JSON string representation of the object
print(ListDomains200Response.to_json())

# convert the object into a dict
list_domains200_response_dict = list_domains200_response_instance.to_dict()
# create an instance of ListDomains200Response from a dict
list_domains200_response_from_dict = ListDomains200Response.from_dict(list_domains200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


