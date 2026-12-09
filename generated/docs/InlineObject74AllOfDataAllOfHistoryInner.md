# InlineObject74AllOfDataAllOfHistoryInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**version** | **int** | The version number. | [optional] 
**notetaker_settings** | **str** | The settings that this version of the configuration set itself. Inherited settings aren&#39;t included. | [optional] 
**deduplication_policy** | **str** | The deduplication policy for this version. | [optional] 
**display_name** | **str** | The display name for this version. Omitted when no display name is set. | [optional] 
**dispatch_disabled_until** | **datetime** | The dispatch suppression timestamp for this version, or &#x60;null&#x60; when dispatch is enabled. | [optional] 
**created_at** | **int** | When this version was created, in Unix timestamp seconds. | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object74_all_of_data_all_of_history_inner import InlineObject74AllOfDataAllOfHistoryInner

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject74AllOfDataAllOfHistoryInner from a JSON string
inline_object74_all_of_data_all_of_history_inner_instance = InlineObject74AllOfDataAllOfHistoryInner.from_json(json)
# print the JSON string representation of the object
print(InlineObject74AllOfDataAllOfHistoryInner.to_json())

# convert the object into a dict
inline_object74_all_of_data_all_of_history_inner_dict = inline_object74_all_of_data_all_of_history_inner_instance.to_dict()
# create an instance of InlineObject74AllOfDataAllOfHistoryInner from a dict
inline_object74_all_of_data_all_of_history_inner_from_dict = InlineObject74AllOfDataAllOfHistoryInner.from_dict(inline_object74_all_of_data_all_of_history_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


