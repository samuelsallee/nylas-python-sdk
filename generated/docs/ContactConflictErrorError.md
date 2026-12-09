# ContactConflictErrorError

The response error object.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | The error type. | [optional] 
**message** | **str** | A safe description of the conflict. | [optional] 
**provider_error** | **str** | The provider error, when available. | [optional] 

## Example

```python
from nylas_python_sdk.models.contact_conflict_error_error import ContactConflictErrorError

# TODO update the JSON string below
json = "{}"
# create an instance of ContactConflictErrorError from a JSON string
contact_conflict_error_error_instance = ContactConflictErrorError.from_json(json)
# print the JSON string representation of the object
print(ContactConflictErrorError.to_json())

# convert the object into a dict
contact_conflict_error_error_dict = contact_conflict_error_error_instance.to_dict()
# create an instance of ContactConflictErrorError from a dict
contact_conflict_error_error_from_dict = ContactConflictErrorError.from_dict(contact_conflict_error_error_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


