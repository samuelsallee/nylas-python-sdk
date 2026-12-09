# EngagementRates


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**open_rate** | **float** | Opened messages as a percentage of messages sent with open tracking. &#x60;null&#x60; when no messages were sent with open tracking. | [optional] 
**click_rate** | **float** | Clicked messages as a percentage of messages sent with link click tracking. &#x60;null&#x60; when no messages were sent with link click tracking. | [optional] 

## Example

```python
from nylas_python_sdk.models.engagement_rates import EngagementRates

# TODO update the JSON string below
json = "{}"
# create an instance of EngagementRates from a JSON string
engagement_rates_instance = EngagementRates.from_json(json)
# print the JSON string representation of the object
print(EngagementRates.to_json())

# convert the object into a dict
engagement_rates_dict = engagement_rates_instance.to_dict()
# create an instance of EngagementRates from a dict
engagement_rates_from_dict = EngagementRates.from_dict(engagement_rates_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


