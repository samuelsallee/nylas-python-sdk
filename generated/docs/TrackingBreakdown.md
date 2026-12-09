# TrackingBreakdown


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**group_by** | **str** | What the rows are grouped by. | [optional] 
**window** | [**Window**](Window.md) |  | [optional] 
**rows** | [**List[TrackingBreakdownRowsInner]**](TrackingBreakdownRowsInner.md) | One row per group, sorted by &#x60;sort&#x60;. | [optional] 

## Example

```python
from nylas_python_sdk.models.tracking_breakdown import TrackingBreakdown

# TODO update the JSON string below
json = "{}"
# create an instance of TrackingBreakdown from a JSON string
tracking_breakdown_instance = TrackingBreakdown.from_json(json)
# print the JSON string representation of the object
print(TrackingBreakdown.to_json())

# convert the object into a dict
tracking_breakdown_dict = tracking_breakdown_instance.to_dict()
# create an instance of TrackingBreakdown from a dict
tracking_breakdown_from_dict = TrackingBreakdown.from_dict(tracking_breakdown_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


