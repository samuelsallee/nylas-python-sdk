# OverridesInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**reminder_minutes** | **int** | The number of minutes before the event start time when a user wants to receive a reminder for this event. | [optional] 
**reminder_method** | **str** | (Google and iCloud only) The method used to notify the user about the event, with separate options and default settings for each provider.  - **Google**:   - Default: &#x60;popup&#x60;   - Options: &#x60;popup&#x60;, &#x60;email&#x60; - **iCloud**:   - Default: &#x60;display&#x60;   - Options: &#x60;display&#x60;, &#x60;sound&#x60; | [optional] 

## Example

```python
from nylas_python_sdk.models.overrides_inner import OverridesInner

# TODO update the JSON string below
json = "{}"
# create an instance of OverridesInner from a JSON string
overrides_inner_instance = OverridesInner.from_json(json)
# print the JSON string representation of the object
print(OverridesInner.to_json())

# convert the object into a dict
overrides_inner_dict = overrides_inner_instance.to_dict()
# create an instance of OverridesInner from a dict
overrides_inner_from_dict = OverridesInner.from_dict(overrides_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


