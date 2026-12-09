# TrackingBreakdownRowsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**tracked_opens** | **int** | The number of messages sent with open tracking on. | [optional] 
**tracked_links** | **int** | The number of messages sent with link click tracking on. | [optional] 
**opened** | **int** | The number of messages with open tracking that were opened at least once. | [optional] 
**clicked** | **int** | The number of messages with link click tracking that had at least one click. | [optional] 
**opens_total** | **int** | The number of opens, including repeat opens. | [optional] 
**clicks_total** | **int** | The number of link clicks, including repeat clicks. | [optional] 
**open_rate** | **float** | Opened messages as a percentage of messages sent with open tracking. &#x60;null&#x60; when no messages were sent with open tracking. | [optional] 
**click_rate** | **float** | Clicked messages as a percentage of messages sent with link click tracking. &#x60;null&#x60; when no messages were sent with link click tracking. | [optional] 
**key** | **str** | The sending domain or sender email address. &#x60;(others)&#x60; for the combined row. | [optional] 
**is_others** | **bool** | &#x60;true&#x60; for the final row that combines every group past &#x60;limit&#x60;. | [optional] 

## Example

```python
from nylas_python_sdk.models.tracking_breakdown_rows_inner import TrackingBreakdownRowsInner

# TODO update the JSON string below
json = "{}"
# create an instance of TrackingBreakdownRowsInner from a JSON string
tracking_breakdown_rows_inner_instance = TrackingBreakdownRowsInner.from_json(json)
# print the JSON string representation of the object
print(TrackingBreakdownRowsInner.to_json())

# convert the object into a dict
tracking_breakdown_rows_inner_dict = tracking_breakdown_rows_inner_instance.to_dict()
# create an instance of TrackingBreakdownRowsInner from a dict
tracking_breakdown_rows_inner_from_dict = TrackingBreakdownRowsInner.from_dict(tracking_breakdown_rows_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


