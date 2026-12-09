# GroupConfiguration1

Multi-host configuration for group event bookings.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**GroupConfiguration1AllOfData**](GroupConfiguration1AllOfData.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.group_configuration1 import GroupConfiguration1

# TODO update the JSON string below
json = "{}"
# create an instance of GroupConfiguration1 from a JSON string
group_configuration1_instance = GroupConfiguration1.from_json(json)
# print the JSON string representation of the object
print(GroupConfiguration1.to_json())

# convert the object into a dict
group_configuration1_dict = group_configuration1_instance.to_dict()
# create an instance of GroupConfiguration1 from a dict
group_configuration1_from_dict = GroupConfiguration1.from_dict(group_configuration1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


