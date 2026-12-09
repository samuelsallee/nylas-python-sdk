# TrackingSummaryMetrics

Open and click rates for the window, compared with the previous window of equal length.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**open_rate** | [**RateTile**](RateTile.md) | Opened messages as a percentage of messages sent with open tracking. | [optional] 
**click_rate** | [**RateTile**](RateTile.md) | Clicked messages as a percentage of messages sent with link click tracking. | [optional] 

## Example

```python
from nylas_python_sdk.models.tracking_summary_metrics import TrackingSummaryMetrics

# TODO update the JSON string below
json = "{}"
# create an instance of TrackingSummaryMetrics from a JSON string
tracking_summary_metrics_instance = TrackingSummaryMetrics.from_json(json)
# print the JSON string representation of the object
print(TrackingSummaryMetrics.to_json())

# convert the object into a dict
tracking_summary_metrics_dict = tracking_summary_metrics_instance.to_dict()
# create an instance of TrackingSummaryMetrics from a dict
tracking_summary_metrics_from_dict = TrackingSummaryMetrics.from_dict(tracking_summary_metrics_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


