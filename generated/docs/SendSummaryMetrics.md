# SendSummaryMetrics

Rates for the window you requested. Each rate has a `status`:  | Rate | `ok` | `warn` | `crit` | | --- | --- | --- | --- | | `delivery_rate` | 95% or more | 90% or more | below 90% | | `bounce_rate` | below 5% | below 10% | 10% or more | | `complaint_rate` | below 0.1% | below 0.3% | 0.3% or more |

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**delivery_rate** | [**SendSummaryMetricsDeliveryRate**](SendSummaryMetricsDeliveryRate.md) |  | [optional] 
**bounce_rate** | [**SendSummaryMetricsBounceRate**](SendSummaryMetricsBounceRate.md) |  | [optional] 
**complaint_rate** | [**SendSummaryMetricsComplaintRate**](SendSummaryMetricsComplaintRate.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.send_summary_metrics import SendSummaryMetrics

# TODO update the JSON string below
json = "{}"
# create an instance of SendSummaryMetrics from a JSON string
send_summary_metrics_instance = SendSummaryMetrics.from_json(json)
# print the JSON string representation of the object
print(SendSummaryMetrics.to_json())

# convert the object into a dict
send_summary_metrics_dict = send_summary_metrics_instance.to_dict()
# create an instance of SendSummaryMetrics from a dict
send_summary_metrics_from_dict = SendSummaryMetrics.from_dict(send_summary_metrics_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


