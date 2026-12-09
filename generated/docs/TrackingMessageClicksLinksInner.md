# TrackingMessageClicksLinksInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**link_index** | **int** | The position of the link in the message, starting at 0. | [optional] 
**url** | **str** | The link. | [optional] 
**clicks** | **int** | The number of clicks on the link. | [optional] 

## Example

```python
from nylas_python_sdk.models.tracking_message_clicks_links_inner import TrackingMessageClicksLinksInner

# TODO update the JSON string below
json = "{}"
# create an instance of TrackingMessageClicksLinksInner from a JSON string
tracking_message_clicks_links_inner_instance = TrackingMessageClicksLinksInner.from_json(json)
# print the JSON string representation of the object
print(TrackingMessageClicksLinksInner.to_json())

# convert the object into a dict
tracking_message_clicks_links_inner_dict = tracking_message_clicks_links_inner_instance.to_dict()
# create an instance of TrackingMessageClicksLinksInner from a dict
tracking_message_clicks_links_inner_from_dict = TrackingMessageClicksLinksInner.from_dict(tracking_message_clicks_links_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


