# SendSummaryMetricsComplaintRate

Complaints as a percentage of complaint-eligible messages (`totals.complaint_eligible`).

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**value** | **float** | The rate for the window, as a percentage from 0 to 100. &#x60;null&#x60; when there is nothing to divide by. | [optional] 
**delta_pp** | **float** | The change from the previous window, in percentage points (&#x60;value&#x60; minus &#x60;prior_value&#x60;). &#x60;null&#x60; when either value is &#x60;null&#x60;. | [optional] 
**prior_value** | **float** | The same rate for the previous window. &#x60;null&#x60; when it can&#39;t be calculated. | [optional] 
**status** | **str** | How the rate compares with healthy limits. &#x60;null&#x60; when the rate is &#x60;null&#x60;. | [optional] 

## Example

```python
from nylas_python_sdk.models.send_summary_metrics_complaint_rate import SendSummaryMetricsComplaintRate

# TODO update the JSON string below
json = "{}"
# create an instance of SendSummaryMetricsComplaintRate from a JSON string
send_summary_metrics_complaint_rate_instance = SendSummaryMetricsComplaintRate.from_json(json)
# print the JSON string representation of the object
print(SendSummaryMetricsComplaintRate.to_json())

# convert the object into a dict
send_summary_metrics_complaint_rate_dict = send_summary_metrics_complaint_rate_instance.to_dict()
# create an instance of SendSummaryMetricsComplaintRate from a dict
send_summary_metrics_complaint_rate_from_dict = SendSummaryMetricsComplaintRate.from_dict(send_summary_metrics_complaint_rate_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


