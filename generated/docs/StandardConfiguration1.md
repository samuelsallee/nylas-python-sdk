# StandardConfiguration1

Single-host configuration for one-on-one bookings.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**StandardConfiguration1AllOfData**](StandardConfiguration1AllOfData.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.standard_configuration1 import StandardConfiguration1

# TODO update the JSON string below
json = "{}"
# create an instance of StandardConfiguration1 from a JSON string
standard_configuration1_instance = StandardConfiguration1.from_json(json)
# print the JSON string representation of the object
print(StandardConfiguration1.to_json())

# convert the object into a dict
standard_configuration1_dict = standard_configuration1_instance.to_dict()
# create an instance of StandardConfiguration1 from a dict
standard_configuration1_from_dict = StandardConfiguration1.from_dict(standard_configuration1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


