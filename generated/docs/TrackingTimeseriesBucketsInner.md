# TrackingTimeseriesBucketsInner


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
**start** | **date** | The first day in the bucket. | [optional] 
**end** | **date** | The last day in the bucket. | [optional] 

## Example

```python
from nylas_python_sdk.models.tracking_timeseries_buckets_inner import TrackingTimeseriesBucketsInner

# TODO update the JSON string below
json = "{}"
# create an instance of TrackingTimeseriesBucketsInner from a JSON string
tracking_timeseries_buckets_inner_instance = TrackingTimeseriesBucketsInner.from_json(json)
# print the JSON string representation of the object
print(TrackingTimeseriesBucketsInner.to_json())

# convert the object into a dict
tracking_timeseries_buckets_inner_dict = tracking_timeseries_buckets_inner_instance.to_dict()
# create an instance of TrackingTimeseriesBucketsInner from a dict
tracking_timeseries_buckets_inner_from_dict = TrackingTimeseriesBucketsInner.from_dict(tracking_timeseries_buckets_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


