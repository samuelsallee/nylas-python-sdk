# AutoConferencing

Let Nylas autocreate the conference link.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**provider** | **str** | The conferencing provider that Nylas uses to create the conference. &#x60;Teams for Business&#x60; is available for Microsoft grants only. | 
**autocreate** | [**AutoConferencingAutocreate**](AutoConferencingAutocreate.md) |  | 

## Example

```python
from nylas_python_sdk.models.auto_conferencing import AutoConferencing

# TODO update the JSON string below
json = "{}"
# create an instance of AutoConferencing from a JSON string
auto_conferencing_instance = AutoConferencing.from_json(json)
# print the JSON string representation of the object
print(AutoConferencing.to_json())

# convert the object into a dict
auto_conferencing_dict = auto_conferencing_instance.to_dict()
# create an instance of AutoConferencing from a dict
auto_conferencing_from_dict = AutoConferencing.from_dict(auto_conferencing_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


