# RateStatus


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **str** | How the rate compares with healthy limits. &#x60;null&#x60; when the rate is &#x60;null&#x60;. | [optional] 

## Example

```python
from nylas_python_sdk.models.rate_status import RateStatus

# TODO update the JSON string below
json = "{}"
# create an instance of RateStatus from a JSON string
rate_status_instance = RateStatus.from_json(json)
# print the JSON string representation of the object
print(RateStatus.to_json())

# convert the object into a dict
rate_status_dict = rate_status_instance.to_dict()
# create an instance of RateStatus from a dict
rate_status_from_dict = RateStatus.from_dict(rate_status_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


