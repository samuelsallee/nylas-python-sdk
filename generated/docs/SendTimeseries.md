# SendTimeseries


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**granularity** | **str** | The bucket size used. | [optional] 
**buckets** | [**List[SendTimeseriesBucketsInner]**](SendTimeseriesBucketsInner.md) | One bucket per period in the window, oldest first, including periods with no messages. | [optional] 

## Example

```python
from nylas_python_sdk.models.send_timeseries import SendTimeseries

# TODO update the JSON string below
json = "{}"
# create an instance of SendTimeseries from a JSON string
send_timeseries_instance = SendTimeseries.from_json(json)
# print the JSON string representation of the object
print(SendTimeseries.to_json())

# convert the object into a dict
send_timeseries_dict = send_timeseries_instance.to_dict()
# create an instance of SendTimeseries from a dict
send_timeseries_from_dict = SendTimeseries.from_dict(send_timeseries_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


