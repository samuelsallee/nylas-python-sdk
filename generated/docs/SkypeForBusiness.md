# SkypeForBusiness

Manually attach Skype for Business details to the event.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**provider** | **str** | The conferencing provider for the event. | [optional] 
**details** | [**SkypeForBusinessDetails**](SkypeForBusinessDetails.md) |  | 

## Example

```python
from nylas_python_sdk.models.skype_for_business import SkypeForBusiness

# TODO update the JSON string below
json = "{}"
# create an instance of SkypeForBusiness from a JSON string
skype_for_business_instance = SkypeForBusiness.from_json(json)
# print the JSON string representation of the object
print(SkypeForBusiness.to_json())

# convert the object into a dict
skype_for_business_dict = skype_for_business_instance.to_dict()
# create an instance of SkypeForBusiness from a dict
skype_for_business_from_dict = SkypeForBusiness.from_dict(skype_for_business_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


