# InlineObject6AllOfData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**application_id** | **str** | The ID of the application the API key is associated with. | [optional] 
**created_at** | **float** | When the API key was created, in seconds using the Unix timestamp format. | [optional] 
**expires_at** | **float** | When the API key will expire, in seconds using the Unix timestamp format. | [optional] 
**id** | **str** | The API key ID. | [optional] 
**name** | **str** | The name of the API key. | [optional] 
**permissions** | **List[str]** | An array of permissions associated with the API key. | [optional] 
**status** | **str** | The status of the API key. | [optional] 
**updated_at** | **float** | When the API key was last updated, in seconds using the Unix timestamp format. | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object6_all_of_data import InlineObject6AllOfData

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject6AllOfData from a JSON string
inline_object6_all_of_data_instance = InlineObject6AllOfData.from_json(json)
# print the JSON string representation of the object
print(InlineObject6AllOfData.to_json())

# convert the object into a dict
inline_object6_all_of_data_dict = inline_object6_all_of_data_instance.to_dict()
# create an instance of InlineObject6AllOfData from a dict
inline_object6_all_of_data_from_dict = InlineObject6AllOfData.from_dict(inline_object6_all_of_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


