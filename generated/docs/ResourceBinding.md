# ResourceBinding


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | The type of resource the principal is bound to. | 
**id** | **str** | The resource&#39;s ID. It must belong to your organization. | 

## Example

```python
from nylas_python_sdk.models.resource_binding import ResourceBinding

# TODO update the JSON string below
json = "{}"
# create an instance of ResourceBinding from a JSON string
resource_binding_instance = ResourceBinding.from_json(json)
# print the JSON string representation of the object
print(ResourceBinding.to_json())

# convert the object into a dict
resource_binding_dict = resource_binding_instance.to_dict()
# create an instance of ResourceBinding from a dict
resource_binding_from_dict = ResourceBinding.from_dict(resource_binding_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


