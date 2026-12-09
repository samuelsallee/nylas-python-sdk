# SendBreakdown


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**group_by** | **str** | What the rows are grouped by. | [optional] 
**window** | [**Window**](Window.md) | The window the rows cover. For &#x60;recipient_domain&#x60;, the window is limited to the last 90 days, and is &#x60;null&#x60; when none of the requested window is that recent. | [optional] 
**rows** | [**List[SendBreakdownRowsInner]**](SendBreakdownRowsInner.md) | One row per group, sorted by &#x60;sort&#x60;. | [optional] 

## Example

```python
from nylas_python_sdk.models.send_breakdown import SendBreakdown

# TODO update the JSON string below
json = "{}"
# create an instance of SendBreakdown from a JSON string
send_breakdown_instance = SendBreakdown.from_json(json)
# print the JSON string representation of the object
print(SendBreakdown.to_json())

# convert the object into a dict
send_breakdown_dict = send_breakdown_instance.to_dict()
# create an instance of SendBreakdown from a dict
send_breakdown_from_dict = SendBreakdown.from_dict(send_breakdown_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


