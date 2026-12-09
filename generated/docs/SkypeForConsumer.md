# SkypeForConsumer

Manually attach Skype for Consumer details to the event.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**provider** | **str** | The conferencing provider for the event. | [optional] 
**details** | [**SkypeForConsumerDetails**](SkypeForConsumerDetails.md) |  | 

## Example

```python
from nylas_python_sdk.models.skype_for_consumer import SkypeForConsumer

# TODO update the JSON string below
json = "{}"
# create an instance of SkypeForConsumer from a JSON string
skype_for_consumer_instance = SkypeForConsumer.from_json(json)
# print the JSON string representation of the object
print(SkypeForConsumer.to_json())

# convert the object into a dict
skype_for_consumer_dict = skype_for_consumer_instance.to_dict()
# create an instance of SkypeForConsumer from a dict
skype_for_consumer_from_dict = SkypeForConsumer.from_dict(skype_for_consumer_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


