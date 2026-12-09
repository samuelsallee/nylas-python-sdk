# EWS1

Create a grant for an on-premises Microsoft Exchange account.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**provider** | **str** | The user&#39;s provider. | 
**settings** | [**EWS1Settings**](EWS1Settings.md) |  | 
**scope** | **List[str]** | A list of scopes for the grant. | [optional] 

## Example

```python
from nylas_python_sdk.models.ews1 import EWS1

# TODO update the JSON string below
json = "{}"
# create an instance of EWS1 from a JSON string
ews1_instance = EWS1.from_json(json)
# print the JSON string representation of the object
print(EWS1.to_json())

# convert the object into a dict
ews1_dict = ews1_instance.to_dict()
# create an instance of EWS1 from a dict
ews1_from_dict = EWS1.from_dict(ews1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


