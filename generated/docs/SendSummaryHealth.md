# SendSummaryHealth

An overall grade for your sending. Health always covers the last 7 days, including today, whatever window you request.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**state** | **str** | &#x60;critical&#x60; when any rate is past its critical line, &#x60;at_risk&#x60; when any rate is past its warning line, and &#x60;healthy&#x60; otherwise. &#x60;insufficient_data&#x60; when fewer messages than &#x60;min_assess_volume&#x60; were sent. | [optional] 
**window** | [**Window**](Window.md) |  | [optional] 
**min_assess_volume** | **int** | The number of messages that must be sent in the last 7 days before health is graded. | [optional] 
**findings** | [**List[SendFinding]**](SendFinding.md) | Up to 3 likely causes when the state is &#x60;at_risk&#x60; or &#x60;critical&#x60;, most serious first. Empty otherwise. | [optional] 

## Example

```python
from nylas_python_sdk.models.send_summary_health import SendSummaryHealth

# TODO update the JSON string below
json = "{}"
# create an instance of SendSummaryHealth from a JSON string
send_summary_health_instance = SendSummaryHealth.from_json(json)
# print the JSON string representation of the object
print(SendSummaryHealth.to_json())

# convert the object into a dict
send_summary_health_dict = send_summary_health_instance.to_dict()
# create an instance of SendSummaryHealth from a dict
send_summary_health_from_dict = SendSummaryHealth.from_dict(send_summary_health_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


