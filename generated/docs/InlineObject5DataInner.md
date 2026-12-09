# InlineObject5DataInner

An API key. The secret key value is not returned when listing keys.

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
from nylas_python_sdk.models.inline_object5_data_inner import InlineObject5DataInner

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject5DataInner from a JSON string
inline_object5_data_inner_instance = InlineObject5DataInner.from_json(json)
# print the JSON string representation of the object
print(InlineObject5DataInner.to_json())

# convert the object into a dict
inline_object5_data_inner_dict = inline_object5_data_inner_instance.to_dict()
# create an instance of InlineObject5DataInner from a dict
inline_object5_data_inner_from_dict = InlineObject5DataInner.from_dict(inline_object5_data_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


