# TrackingSummary


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**totals** | [**EngagementCounts**](EngagementCounts.md) |  | [optional] 
**metrics** | [**TrackingSummaryMetrics**](TrackingSummaryMetrics.md) |  | [optional] 
**prior_period** | [**Window**](Window.md) | The previous window of equal length that the rates are compared with. &#x60;null&#x60; when it&#39;s older than the data Nylas keeps. | [optional] 

## Example

```python
from nylas_python_sdk.models.tracking_summary import TrackingSummary

# TODO update the JSON string below
json = "{}"
# create an instance of TrackingSummary from a JSON string
tracking_summary_instance = TrackingSummary.from_json(json)
# print the JSON string representation of the object
print(TrackingSummary.to_json())

# convert the object into a dict
tracking_summary_dict = tracking_summary_instance.to_dict()
# create an instance of TrackingSummary from a dict
tracking_summary_from_dict = TrackingSummary.from_dict(tracking_summary_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


