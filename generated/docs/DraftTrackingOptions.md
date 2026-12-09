# DraftTrackingOptions

The tracking options set on the draft. Returned for Google drafts when you update a draft.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**opens** | **bool** | When &#x60;true&#x60;, shows that message open tracking is enabled. | [optional] 
**links** | **bool** | When &#x60;true&#x60;, shows that link clicked tracking is enabled. | [optional] 
**thread_replies** | **bool** | When &#x60;true&#x60;, shows that thread replied tracking is enabled. | [optional] 
**label** | **str** | A label describing the message tracking purpose. | [optional] 

## Example

```python
from nylas_python_sdk.models.draft_tracking_options import DraftTrackingOptions

# TODO update the JSON string below
json = "{}"
# create an instance of DraftTrackingOptions from a JSON string
draft_tracking_options_instance = DraftTrackingOptions.from_json(json)
# print the JSON string representation of the object
print(DraftTrackingOptions.to_json())

# convert the object into a dict
draft_tracking_options_dict = draft_tracking_options_instance.to_dict()
# create an instance of DraftTrackingOptions from a dict
draft_tracking_options_from_dict = DraftTrackingOptions.from_dict(draft_tracking_options_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


