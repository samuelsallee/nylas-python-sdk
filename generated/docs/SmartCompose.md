# SmartCompose

A Smart Compose request.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**prompt** | **str** | The prompt that Smart Compose uses to generate a message suggestion. | 

## Example

```python
from nylas_python_sdk.models.smart_compose import SmartCompose

# TODO update the JSON string below
json = "{}"
# create an instance of SmartCompose from a JSON string
smart_compose_instance = SmartCompose.from_json(json)
# print the JSON string representation of the object
print(SmartCompose.to_json())

# convert the object into a dict
smart_compose_dict = smart_compose_instance.to_dict()
# create an instance of SmartCompose from a dict
smart_compose_from_dict = SmartCompose.from_dict(smart_compose_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


