# AlertRuleRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**metric** | **str** | The rate to watch. &#x60;bounce_rate&#x60; and &#x60;complaint_rate&#x60; fire when the rate goes above the threshold, and &#x60;delivery_rate&#x60; fires when it goes below. | [optional] 
**threshold** | **float** | The threshold, as a percentage with up to 2 decimal places. For &#x60;bounce_rate&#x60; and &#x60;complaint_rate&#x60;, at least 0 and less than 100. For &#x60;delivery_rate&#x60;, more than 0 and at most 100. The rule fires only when the rate is past the threshold, not equal to it. | [optional] 
**window_hours** | **int** | How many hours of sending the rate covers, from 1 to 24. | [optional] 
**min_volume** | **int** | The minimum number of messages a sending domain must send in the window before the rule can fire. Use it to avoid alerts on low volume, where one bounce is a high rate. For a &#x60;complaint_rate&#x60; rule, this is the number of complaint-eligible messages. | [optional] [default to 0]

## Example

```python
from nylas_python_sdk.models.alert_rule_request import AlertRuleRequest

# TODO update the JSON string below
json = "{}"
# create an instance of AlertRuleRequest from a JSON string
alert_rule_request_instance = AlertRuleRequest.from_json(json)
# print the JSON string representation of the object
print(AlertRuleRequest.to_json())

# convert the object into a dict
alert_rule_request_dict = alert_rule_request_instance.to_dict()
# create an instance of AlertRuleRequest from a dict
alert_rule_request_from_dict = AlertRuleRequest.from_dict(alert_rule_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


