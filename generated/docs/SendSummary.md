# SendSummary


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**health** | [**SendSummaryHealth**](SendSummaryHealth.md) |  | [optional] 
**totals** | [**Counts**](Counts.md) |  | [optional] 
**metrics** | [**SendSummaryMetrics**](SendSummaryMetrics.md) |  | [optional] 
**prior_period** | [**Window**](Window.md) | The previous window of equal length that the rates are compared with. &#x60;null&#x60; when it&#39;s older than the data Nylas keeps. | [optional] 

## Example

```python
from nylas_python_sdk.models.send_summary import SendSummary

# TODO update the JSON string below
json = "{}"
# create an instance of SendSummary from a JSON string
send_summary_instance = SendSummary.from_json(json)
# print the JSON string representation of the object
print(SendSummary.to_json())

# convert the object into a dict
send_summary_dict = send_summary_instance.to_dict()
# create an instance of SendSummary from a dict
send_summary_from_dict = SendSummary.from_dict(send_summary_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


