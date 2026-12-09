# WebEx

Manually attach WebEx details to the event.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**provider** | **str** | The conferencing provider for the event. | [optional] 
**details** | [**WebExDetails**](WebExDetails.md) |  | 

## Example

```python
from nylas_python_sdk.models.web_ex import WebEx

# TODO update the JSON string below
json = "{}"
# create an instance of WebEx from a JSON string
web_ex_instance = WebEx.from_json(json)
# print the JSON string representation of the object
print(WebEx.to_json())

# convert the object into a dict
web_ex_dict = web_ex_instance.to_dict()
# create an instance of WebEx from a dict
web_ex_from_dict = WebEx.from_dict(web_ex_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


