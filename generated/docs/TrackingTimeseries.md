# TrackingTimeseries


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**granularity** | **str** | The bucket size used. | [optional] 
**buckets** | [**List[TrackingTimeseriesBucketsInner]**](TrackingTimeseriesBucketsInner.md) | One bucket per period in the window, oldest first, including periods with no messages. | [optional] 

## Example

```python
from nylas_python_sdk.models.tracking_timeseries import TrackingTimeseries

# TODO update the JSON string below
json = "{}"
# create an instance of TrackingTimeseries from a JSON string
tracking_timeseries_instance = TrackingTimeseries.from_json(json)
# print the JSON string representation of the object
print(TrackingTimeseries.to_json())

# convert the object into a dict
tracking_timeseries_dict = tracking_timeseries_instance.to_dict()
# create an instance of TrackingTimeseries from a dict
tracking_timeseries_from_dict = TrackingTimeseries.from_dict(tracking_timeseries_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


