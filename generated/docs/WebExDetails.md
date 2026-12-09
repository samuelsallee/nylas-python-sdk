# WebExDetails

An object that contains WebEx conferencing details.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**url** | **str** | The URL for the WebEx conference. | 
**password** | **str** | The password for the WebEx conference, if applicable. | [optional] 
**pin** | **str** | The PIN for the WebEx conference, if applicable. | [optional] 
**phone** | **List[str]** | The phone number associated with the WebEx conference. | [optional] 

## Example

```python
from nylas_python_sdk.models.web_ex_details import WebExDetails

# TODO update the JSON string below
json = "{}"
# create an instance of WebExDetails from a JSON string
web_ex_details_instance = WebExDetails.from_json(json)
# print the JSON string representation of the object
print(WebExDetails.to_json())

# convert the object into a dict
web_ex_details_dict = web_ex_details_instance.to_dict()
# create an instance of WebExDetails from a dict
web_ex_details_from_dict = WebExDetails.from_dict(web_ex_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


