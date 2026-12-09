# DraftsCustomHeadersInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] 
**value** | **str** |  | [optional] 

## Example

```python
from nylas_python_sdk.models.drafts_custom_headers_inner import DraftsCustomHeadersInner

# TODO update the JSON string below
json = "{}"
# create an instance of DraftsCustomHeadersInner from a JSON string
drafts_custom_headers_inner_instance = DraftsCustomHeadersInner.from_json(json)
# print the JSON string representation of the object
print(DraftsCustomHeadersInner.to_json())

# convert the object into a dict
drafts_custom_headers_inner_dict = drafts_custom_headers_inner_instance.to_dict()
# create an instance of DraftsCustomHeadersInner from a dict
drafts_custom_headers_inner_from_dict = DraftsCustomHeadersInner.from_dict(drafts_custom_headers_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


