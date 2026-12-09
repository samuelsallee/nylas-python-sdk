# SendSummaryMetricsBounceRate

Hard bounces as a percentage of sent messages.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**value** | **float** | The rate for the window, as a percentage from 0 to 100. &#x60;null&#x60; when there is nothing to divide by. | [optional] 
**delta_pp** | **float** | The change from the previous window, in percentage points (&#x60;value&#x60; minus &#x60;prior_value&#x60;). &#x60;null&#x60; when either value is &#x60;null&#x60;. | [optional] 
**prior_value** | **float** | The same rate for the previous window. &#x60;null&#x60; when it can&#39;t be calculated. | [optional] 
**status** | **str** | How the rate compares with healthy limits. &#x60;null&#x60; when the rate is &#x60;null&#x60;. | [optional] 

## Example

```python
from nylas_python_sdk.models.send_summary_metrics_bounce_rate import SendSummaryMetricsBounceRate

# TODO update the JSON string below
json = "{}"
# create an instance of SendSummaryMetricsBounceRate from a JSON string
send_summary_metrics_bounce_rate_instance = SendSummaryMetricsBounceRate.from_json(json)
# print the JSON string representation of the object
print(SendSummaryMetricsBounceRate.to_json())

# convert the object into a dict
send_summary_metrics_bounce_rate_dict = send_summary_metrics_bounce_rate_instance.to_dict()
# create an instance of SendSummaryMetricsBounceRate from a dict
send_summary_metrics_bounce_rate_from_dict = SendSummaryMetricsBounceRate.from_dict(send_summary_metrics_bounce_rate_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


