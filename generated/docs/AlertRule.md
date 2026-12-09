# AlertRule

A rule that sends an `alert.triggered` webhook when a sending domain's rate crosses a threshold.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** | The ID of the alert rule. | [optional] 
**application_id** | **str** | The ID of your Nylas application. | [optional] 
**metric** | **str** | The rate the rule watches. &#x60;bounce_rate&#x60; is hard bounces as a percentage of sent messages, &#x60;complaint_rate&#x60; is complaints as a percentage of complaint-eligible messages, and &#x60;delivery_rate&#x60; is delivered messages as a percentage of sent messages. | [optional] 
**direction** | **str** | Whether the rule fires when the rate goes above or below the threshold. Set by the metric: &#x60;above&#x60; for &#x60;bounce_rate&#x60; and &#x60;complaint_rate&#x60;, &#x60;below&#x60; for &#x60;delivery_rate&#x60;. | [optional] 
**threshold** | **float** | The threshold, as a percentage. | [optional] 
**window_hours** | **int** | How many hours of sending the rate covers. | [optional] 
**min_volume** | **int** | The minimum number of messages a sending domain must send in the window before the rule can fire. For a &#x60;complaint_rate&#x60; rule, this is the number of complaint-eligible messages. | [optional] 
**created_at** | **int** | When the rule was created, as a Unix timestamp in seconds. | [optional] 
**updated_at** | **int** | When the rule was last updated, as a Unix timestamp in seconds. | [optional] 

## Example

```python
from nylas_python_sdk.models.alert_rule import AlertRule

# TODO update the JSON string below
json = "{}"
# create an instance of AlertRule from a JSON string
alert_rule_instance = AlertRule.from_json(json)
# print the JSON string representation of the object
print(AlertRule.to_json())

# convert the object into a dict
alert_rule_dict = alert_rule_instance.to_dict()
# create an instance of AlertRule from a dict
alert_rule_from_dict = AlertRule.from_dict(alert_rule_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


