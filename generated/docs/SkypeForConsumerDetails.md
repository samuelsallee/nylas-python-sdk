# SkypeForConsumerDetails

An object that contains Skype for Consumer conferencing details.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**url** | **str** | The URL for the Skype for Consumer conference. | 

## Example

```python
from nylas_python_sdk.models.skype_for_consumer_details import SkypeForConsumerDetails

# TODO update the JSON string below
json = "{}"
# create an instance of SkypeForConsumerDetails from a JSON string
skype_for_consumer_details_instance = SkypeForConsumerDetails.from_json(json)
# print the JSON string representation of the object
print(SkypeForConsumerDetails.to_json())

# convert the object into a dict
skype_for_consumer_details_dict = skype_for_consumer_details_instance.to_dict()
# create an instance of SkypeForConsumerDetails from a dict
skype_for_consumer_details_from_dict = SkypeForConsumerDetails.from_dict(skype_for_consumer_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


