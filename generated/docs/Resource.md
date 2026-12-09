# Resource


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**building** | **str** | The building where the room is located. For Google, this is the building ID rather than its display name. | [optional] 
**capacity** | **int** | The number of people the room can seat. Always returned, and &#x60;0&#x60; when the provider has no capacity for the room. | 
**email** | **str** | The email address associated with the room resource. | 
**floor_name** | **str** | The name of the floor where the room is located. | [optional] 
**floor_number** | **int** | (Microsoft only) The floor number where the room is located. Omitted when it&#39;s &#x60;0&#x60; or not set. | [optional] 
**floor_section** | **str** | (Google only) The section of the floor where the room is located. | [optional] 
**name** | **str** | The display name of the room resource. Omitted when the provider doesn&#39;t return one. | [optional] 
**object** | **str** | The object type (in this case, &#x60;room_resource&#x60;). | 

## Example

```python
from nylas_python_sdk.models.resource import Resource

# TODO update the JSON string below
json = "{}"
# create an instance of Resource from a JSON string
resource_instance = Resource.from_json(json)
# print the JSON string representation of the object
print(Resource.to_json())

# convert the object into a dict
resource_dict = resource_instance.to_dict()
# create an instance of Resource from a dict
resource_from_dict = Resource.from_dict(resource_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


