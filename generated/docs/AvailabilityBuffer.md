# AvailabilityBuffer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**before** | **int** | The amount of buffer time to add before meetings, in increments of five minutes. For example, if an account has a meeting scheduled from 10:00–11:00a.m., and you set a &#x60;before&#x60; buffer of 30 minutes, Nylas treats 9:30–11:00a.m. as busy.  This value must be between 0 and 120, and must be divisible by 5. | [optional] [default to 0]
**after** | **int** | The amount of buffer time to add after meetings, in increments of five minutes. For example, if an account has a meeting scheduled from 10:00–11:00a.m., and you set an &#x60;after&#x60; buffer of 15 minutes, Nylas treats 10:00–11:15a.m. as busy.  This value must be between 0 and 120, and must be divisible by 5. | [optional] [default to 0]

## Example

```python
from nylas_python_sdk.models.availability_buffer import AvailabilityBuffer

# TODO update the JSON string below
json = "{}"
# create an instance of AvailabilityBuffer from a JSON string
availability_buffer_instance = AvailabilityBuffer.from_json(json)
# print the JSON string representation of the object
print(AvailabilityBuffer.to_json())

# convert the object into a dict
availability_buffer_dict = availability_buffer_instance.to_dict()
# create an instance of AvailabilityBuffer from a dict
availability_buffer_from_dict = AvailabilityBuffer.from_dict(availability_buffer_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


